"""Generator side of a paired 3+1-dimensional comoving dust-tracer experiment."""
from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "collar_measurement"))
import wedge_records as angular


def proper_time(eta, b):
    return eta - b * eta**2 + b**2 * eta**3 / 3


def point_cloud(rng, rho, radius, width, end, b):
    # Finite annular window includes both normal and deliberately buried instruments.
    inner, outer = radius - 3*width, radius + 2*width
    spatial_volume = 4*np.pi*(outer**3-inner**3)/3
    # Independent thinning by a^4 of a homogeneous process in conformal coordinates.
    n = rng.poisson(rho * spatial_volume * end)
    times = rng.uniform(0, end, n)
    times = times[rng.random(n) < (1-b*times)**8]
    n = len(times)
    radii = np.cbrt(inner**3 + rng.random(n)*(outer**3-inner**3))
    directions = rng.normal(size=(n, 3))
    directions /= np.linalg.norm(directions, axis=1)[:, None]
    return times, radii[:, None]*directions, directions, radii


def instruments(radius, width, end, edge):
    times, xyz, radial, axes, tracks = [], [], [], [], []
    records = []
    for level in range(2):
        station_r = radius - 1.5*level*width
        level_tracks = []
        for k, (station, direction) in enumerate(angular.ANGLES.items()):
            unit = np.asarray(direction)/np.linalg.norm(direction)
            inner = f"i{k}"
            exterior = f"v{k}"
            def mark(device, role, t, r):
                index = len(times)
                times.append(t)
                radial.append(r)
                axes.append(k)
                xyz.append(unit*r)
                records.append([index,device,role])
                return index
            before = mark(station, "before", 0, station_r)
            after = mark(station, "after", end, station_r)
            sides = []
            bracket = []
            for role, t in (("before",0), ("after",end)):
                sites = [mark(inner,role,t,station_r-width), mark(exterior,role,t,station_r+width)]
                sides.append(sites)
                bracket.append([int(r <= edge) for r in (station_r-width,station_r,station_r+width)])
            send = mark(station, "send", 1/32, station_r)
            reflect = mark(inner, "reflect", 1/32+width, station_r-width)
            receive = mark(station, "receive", 1/32+2*width, station_r)
            level_tracks.append(dict(station=station, inner=inner, exterior=exterior, before=before,
                                     after=after, side_events=sides, bracket=bracket, echo=[send,reflect,receive]))
        tracks.append(level_tracks)
    if len(set(zip(times,radial,axes,strict=True))) != len(times):
        raise ValueError('Coincident device events')
    return np.array(times), np.asarray(xyz), np.array(radial), np.array(axes), tracks, records


def order(times, xyz, apparatus_r, axes, labels, verify):
    # The comoving light cones are Minkowski cones. The time window bounds the
    # distance of any comparable pair, so this spatial search is exhaustive.
    end = float(np.ptp(times))
    pairs = cKDTree(xyz).query_pairs(np.nextafter(end+1e-12,np.inf), output_type="ndarray")
    i,j = pairs.T
    dt = times[j] - times[i]
    diff = xyz[j]-xyz[i]
    sep = np.einsum("ij,ij->i",diff,diff)
    cone = dt**2-sep
    nd = len(axes)
    devices = (i<nd) & (j<nd)
    m = np.flatnonzero(devices)
    same = m[axes[i[m]] == axes[j[m]]]
    # Dyadic times and radii are exact here, including the deliberately inserted null legs.
    cone[same] = dt[same]**2 - (apparatus_r[j[same]]-apparatus_r[i[same]])**2
    # Avoid silent floating-point classification of sprinkling points within a small
    # absolute squared-distance margin of a computed cone.
    if np.any((~devices) & (np.abs(cone)<1e-13)):
        raise ArithmeticError("Ambiguous near-null stochastic pair")
    selected = (dt != 0) & (cone >= 0)
    past = np.where(dt[selected]>0,i[selected],j[selected])
    future = np.where(dt[selected]>0,j[selected],i[selected])
    relation = np.column_stack([labels[past],labels[future]])
    if verify:
        # Independent all-event scan from all device events and 64 sprinkling
        # anchors. Resolves prescribed collinear null legs in radial coordinates.
        anchors = list(range(nd)) + np.linspace(nd,len(times)-1,64,dtype=int).tolist()
        for anchor in anchors:
            delta = times-times[anchor]
            d2 = np.sum(np.square(xyz-xyz[anchor]),axis=1)
            if anchor < nd:
                same_axis = np.flatnonzero(axes == axes[anchor])
                d2[same_axis] = (apparatus_r[same_axis]-apparatus_r[anchor])**2
            comparable = delta**2 >= d2
            targets = set(labels[comparable & (delta>0)])
            sources = set(labels[comparable & (delta<0)])
            if (targets != set(labels[future[past==anchor]])
                    or sources != set(labels[past[future==anchor]])):
                raise AssertionError("Independent all-event cone scan disagrees")
    sub = (past<nd) & (future<nd)
    return relation, relation[sub].tolist()


def history(plan, radius, b, rho, seed, verify=False):
    rng = np.random.default_rng(seed)
    end, width = plan["conformal_window"], plan["collar_comoving_width"]
    edge = radius + int(rng.integers(2,15))*width/16
    t,x,n,r = point_cloud(rng,rho,radius,width,end,b)
    it,ix,ir,axes,tracks,records = instruments(radius,width,end,edge)
    ndev = len(it)
    labels = rng.permutation(ndev+len(t))
    relation, instrument_pairs = order(np.r_[it,t], np.vstack((ix,x)), ir, axes, labels, verify)
    for level in tracks:
        for track in level:
            track["before"],track["after"] = (int(labels[track[k]]) for k in ("before","after"))
            track["echo"] = labels[track["echo"]].tolist()
            track["side_events"] = labels[track["side_events"]].tolist()
    for row in records:
        row[0] = int(labels[row[0]])
    q = rng.integers(-10,11,4).tolist()
    if not any(q):
        q[0] = 1
    norm1,norm2 = angular.perpendicular_frame(q)
    in_lune = (n @ np.asarray(norm1) > 0) & (n @ np.asarray(norm2) > 0)
    in_band = (1/32<n[:,2]) & (n[:,2]<17/32)
    restricted = (r>=radius-width) & (r<=radius)
    buried = (r>=radius-2.5*width) & (r<=radius-1.5*width)
    exact_b = Fraction(str(b))
    tick_rate = plan["ticks_per_proper_time"]
    ticks = [proper_time(eta,exact_b)*tick_rate for eta in (Fraction(1,32),Fraction(1,16))]
    if any(tick.denominator!=1 for tick in ticks):
        raise ValueError("Clock resolution does not represent event time")
    # Compare against duration on the clock; generator-only consistency of the drift bound.
    if 2*b/(1-b*end)**3 > plan["log_rate_bound"]:
        raise ValueError("Uncertified rate")
    a_end = (1-b*end)**2
    return dict(tracks=tracks, records=records, pairs=instrument_pairs, ndev=ndev,
                event_ids=labels[ndev:], normal=restricted, buried=buried,
                lune=in_lune, band=in_band, lune_reports=angular.lune_records(q),
                true_area=4*np.pi*(edge*a_end)**2, radial_truth=edge*a_end,
                duration=float(proper_time(Fraction(1,8),exact_b)),
                rho=rho, kappa=plan["log_rate_bound"], tick_size=1/tick_rate,
                ticks=list(map(int,ticks)), npoints=len(t), relation=relation)


def packet(h, mode):
    # The two material/side detector arrays are level-specific; only the selected
    # preparation is exposed. The point IDs are an independent random permutation.
    level = int(mode=="buried_station")
    tracks = []
    full = {k:angular.HIT for k in angular.ANGLES}
    reports = h["lune_reports"] if mode=="wedge" else full
    if mode in ("open_band","misdeclared_band"):
        reports = angular.band_records()
    for original in h["tracks"][level]:
        track = dict(original, ticks=h["ticks"], coverage=reports[original["station"]])
        tracks.append(track)
    count_mask = h["buried" if level else "normal"].copy()
    if mode=="wedge":
        count_mask &= ~h["lune"]
    elif mode in ("open_band","misdeclared_band"):
        count_mask &= ~h["band"]
    size = h["ndev"]//2
    records = h["records"][level*size:(level+1)*size]
    allowed = {row[0] for row in records}
    pairs = [pair for pair in h["pairs"] if pair[0] in allowed and pair[1] in allowed]
    if mode=="lost_echo":
        lost = tracks[0]["echo"][1]
        records = [row for row in records if row[0]!=lost]
    if mode=="broken_track":
        # A valid early record from a different station is falsely assigned to this track.
        tracks[0] = dict(tracks[0], before=tracks[1]["before"])
    return dict(protocol=angular.OPEN_CLASS if mode.startswith("open_") else angular.LUNE_CLASS,
                duration=h["duration"],tick_size=h["tick_size"],rho=h["rho"],kappa=h["kappa"],
                tracks=tracks,records=records,pairs=pairs,count_ids=h["event_ids"][count_mask].tolist())
