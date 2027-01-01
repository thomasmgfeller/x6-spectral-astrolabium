"""Ideal track/hold. Times in ps, resistance in ohm, capacitance in fF."""
import json
import math

def main():
    rows = []
    for r, c in [(25,40/math.log(2)),(25,40/math.log(2)+1.1),(30,141.22),(20,21.35),(20,22.33)]:
        tau = r*c/1000
        half = tau*math.log(2)
        # Step at -a. Only the part before disconnection charges D by t=0.
        a = half+.25
        direct = 1-math.exp(-a/tau)
        held = 1-math.exp(-max(0,a-.5)/tau)
        assert held < .5 < direct
        # Step while open. Held value stays at its old rail until reconnect.
        # Worst 100 ps plateau: discard 4 ps at the near end and 1.1 ps
        # of possible interruption. At 900 ps minimum spacing no second hold.
        residual = math.exp(-94.9/tau)
        assert residual < 1e-9
        rows.append(dict(R=r,C=c,half_ps=half,lead_ps=a,
                         rising=[direct,held],falling=[1-direct,1-held],
                         residual_bound=residual,reconnect_half_ps=.5+half))
    print(json.dumps(rows,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
