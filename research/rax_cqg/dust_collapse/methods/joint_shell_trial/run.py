"""Generate observations, read every packet, then score against held-out geometry."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from scipy.stats import beta

from generator import history, packet
from reader import read

HERE = Path(__file__).resolve().parent


def encode(data):
    return json.dumps(data, ensure_ascii=True, sort_keys=True, separators=(",",":"), allow_nan=False).encode()


def band(values):
    return [float(min(values)),float(max(values))]


def summarize(rows):
    result = {}
    for mode in rows[0]["reads"]:
        group = [r["reads"][mode] for r in rows]
        result[mode] = dict(status=dict(sorted(Counter(g["status"] for g in group).items())),
                            released=sum(g["status"]=="area" for g in group))
    for row in rows:
        truth = row["outer_area"]
        for reading in row["reads"].values():
            if reading["status"]=="area":
                lo,hi = reading["area"]
                reading["covers"] = bool(lo<=truth<=hi)
                reading["within_5_percent"] = bool(.95*truth<=lo and hi<=1.05*truth)
    for mode in result:
        release = [r for r in rows if r["reads"][mode]["status"]=="area"]
        if release:
            result[mode].update(
                covers=sum(r["reads"][mode]["covers"] for r in release),
                within_5_percent=sum(r["reads"][mode]["within_5_percent"] for r in release),
                endpoint_errors=band([v/r["outer_area"]-1 for r in release for v in r["reads"][mode]["area"]]))
    return result


def run(outdir):
    plan_bytes = (HERE/"plan.json").read_bytes()
    plan = json.loads(plan_bytes)
    seeds = np.random.SeedSequence(plan["seed"]).spawn(
        len(plan["geometries"])*len(plan["sprinkling_intensities"])*plan["replicates_per_geometry_and_intensity"])
    outdir.mkdir(parents=True,exist_ok=True)
    readings, truths = [], []
    for cell,(radius,b) in enumerate(plan["geometries"]):
        for rho in plan["sprinkling_intensities"]:
            for index in range(plan["replicates_per_geometry_and_intensity"]):
                case = len(readings)
                h = history(plan,radius,b,rho,seeds[case],verify=index==0)
                graph = h.pop("relation")
                # Stable order fingerprint across query-pair iteration order.
                canonical = np.ascontiguousarray(graph[np.lexsort((graph[:,1],graph[:,0]))],dtype="<i8")
                graph_hash = sha256(canonical.tobytes()).hexdigest()
                row = dict(case=case,geometry=cell,intensity=rho,n_sprinkled=h["npoints"],
                           order_pairs=len(graph),graph_sha256=graph_hash,reads={})
                for mode in plan["modes"]:
                    data = packet(h, mode)
                    answer = read(data)
                    record = dict(answer,accepted_count=len(data["count_ids"]),packet_sha256=sha256(encode(data)).hexdigest())
                    row["reads"][mode] = record
                    if (case,mode)==(0,"full"):
                        (outdir/"blind-example.json.gz").write_bytes(gzip.compress(encode(data),mtime=0))
                readings.append(row)
                truths.append(h["true_area"])
    # Only now join keys and evaluate. Each mode was read by the same coordinate-free function.
    for row, truth in zip(readings,truths,strict=True):
        row["outer_area"] = truth
    scores = summarize(readings)
    by_cell = []
    for cell,_ in enumerate(plan["geometries"]):
        for rho in plan["sprinkling_intensities"]:
            subset = [r for r in readings if r["geometry"]==cell and r["intensity"]==rho]
            by_cell.append(dict(geometry=cell,intensity=rho,n=len(subset),full=summarize(subset)["full"]))
    report = dict(plan_sha256=sha256(plan_bytes).hexdigest(),
                  histories=len(readings),paired_packets=len(readings)*len(plan["modes"]),
                  counts=dict(sprinkled=sum(r["n_sprinkled"] for r in readings),
                              order_pairs=sum(r["order_pairs"] for r in readings)),
                  full_cells=by_cell,modes=scores)
    wedge_releases = scores["wedge"]["released"]
    report["wedge_false_release_95_one_sided_upper_empirical"] = (
        float(beta.ppf(.95,1+wedge_releases,len(readings)-wedge_releases)) if wedge_releases<len(readings) else 1.)
    (outdir/"results.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    (outdir/"runs.jsonl").write_bytes(b"\n".join(map(encode,readings))+b"\n")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,required=True)
    run(parser.parse_args().out)
