# SPDX-License-Identifier: Apache-2.0
"""N139–143. Adapted from N129-138, energie/test.py and bilanz/test.py.
Continuous tap, independent latches, hub readout and residual balance."""
from fractions import Fraction as Q

rows = {1: [-73240,-154481,80682,-8261,310600],
        -1: [219720,-136431,82980,-14105,318216]}
H = Q(1,2)
T = 32

def stroke(u,k):
    # Two masses, implicit midpoint. Equal and opposite drive and spring forces.
    v = u/(1+k*H)
    d = v
    force = u-k*d/2
    assert v == force and (v/2 - (-v/2)) == d
    work = u*(v/2) + (-u)*(-v/2)
    assert work == v*v + k*d*d/2
    assert abs(force) <= abs(u) and abs(k*d/2) <= abs(u)
    return d,work

def experiment(sign,p,bits):
    d = rows[sign] + rows[sign][-2::-1]
    def free(a):
        return -sum(d[i]*a[-i] for i in range(1,9))/Q(d[0])
    history, commands = [Q(0)]*14, [Q(0)]*6
    z = [Q(0)]*2
    links = [[Q(1),Q(0),Q(0)],[Q(0)]*3]
    tank = [Q(0)]*2
    paid = [Q(0)]*2
    used = [0,0]
    stop = [None,None]
    alarms = []
    packets = []
    def balance():
        network = sum(x*x for x in z+links[0]+links[1])/2
        assert min(tank)>=0 and network + sum(tank)+sum(paid) == H
        return network
    boundary=0
    for j in range(T):
        for arrival,receiver in alarms:
            if j==arrival and stop[receiver] is None:
                stop[receiver]=(j,'remote')
        if all(stop): break
        boundary=j+1
        # Past the first stop, flush only already available data.
        predicted = history[-14:-6]
        if bits: predicted = [Q(round(x*2**bits),2**bits) for x in predicted]
        for old in commands[-6:]:
            predicted.append(free(predicted)+128*old/d[0])
        ask = -free(predicted)*d[0]/128
        if bits:
            assert abs(history[-4])<=Q(1,16)
            for i in range(2):
                if stop[i] is None:
                    packets.append((j,j+3,bits-2))
        r = [l.pop(0) for l in links]
        for i in range(2):
            u = (ask if i==0 else sign*ask) if stop[i] is None else Q(0)
            links[1-i].append((3*r[i]-4*z[i])/5)
            h = (3*z[i]+4*r[i])/5
            z[i] = h/(1+1024*u*u)
            g = (h*h-z[i]*z[i])/2
            assert 0<=g<=1024*h*h*u*u
            tank[i] += g
            if j==7:
                assert (z[i]!=h)==bool(u and h)
                if not bits:
                    print('raw7',i,h)
            if stop[i] is not None: continue
            if abs(u)>1 or tank[i]<u*u:
                stop[i]=(j,'force' if abs(u)>1 else 'tank')
                alarms.append((j+3,1-i))
                print('failure',j,'AB'[i], 'tank,current_need_floor12', int(tank[i]*10**12), int(u*u*10**12))
                packets.append((j,j+3,1))
                continue
            hub,work=stroke(u,0)
            assert hub==u and work==u*u
            small,load=stroke(u,2)
            assert small==u/2 and load==u*u/2
            if u:
                assert 128*small/d[0] != 128*hub/d[0]
            tank[i]-=work
            paid[i]+=work
            used[i]+=int(bool(u))
        balance()
        if not any(stop):
            w = free(history)+(ask+(p if not j else 0))*128/d[0]
            commands.append(ask)
            # Exact plant history must not be rounded before updating the plant.
            history.append(w)
        else:
            history.append(Q(0))
            commands.append(ask)
    net = balance()
    # Boundary after the last processed contact, before new receipts.
    sent=sum(b for _,_,b in packets)
    for t in range(boundary+4):
        emitted=sum(b for src,_,b in packets if src<t)
        flight=sum(b for src,dst,b in packets if src<t<=dst)
        absorbed=sum(b for _,dst,b in packets if dst<t)
        assert emitted==flight+absorbed
        if t==boundary:
            print('channel',sent,flight,absorbed)
    assert sent==absorbed
    assert net+sum(tank)==H-sum(paid)
    assert not (z==[0,0] and links==[[1,0,0],[0,0,0]] and tank==[0,0])
    if not p: assert net==H and not any(used)
    if sign==1 and p==Q(1,5000):
        assert stop==([(8,'tank')]*2 if bits else [(12,'tank'),(15,'remote')])
    if sign==-1 and p==Q(49,500): assert stop==[None,None]
    if sign==1 and p==Q(1,16384):
        assert stop==([(9,'tank')]*2 if bits else [None,None])
        if not bits: assert int(sum(paid)*10**12)==28634156260
    print('+' if sign==1 else '-',p,bits, *[s or 'end' for s in stop],
          'pairs',*used,'floor12 network tanks paid',*[int(x*10**12) for x in (net,*tank,*paid)])
    return stop,paid,net

for sign,p in [(1,Q(1,5000)),(-1,Q(49,500)),(1,Q(1,16384)),(1,Q(0)),(-1,Q(0)),(1,Q(1,4096)),(-1,Q(1,4096))]:
    for bits in [0,20]:
        experiment(sign,p,bits)
print('PASS N139–143 | free mechanical pair, ideal readout | full physical cycle HOLD')
