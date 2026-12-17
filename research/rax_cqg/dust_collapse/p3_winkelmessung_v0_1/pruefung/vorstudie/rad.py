# SPDX-License-Identifier: Apache-2.0
"""Unabhängiger Leser für den Betrag des Radimpulses q und die freien Winkelwege."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
KERN=ROOT/('vorstudie/'*4)/'kern'
sys.path.insert(0,str(KERN))
from intervall import I,B,ONE
def sample(z,zero=False):
    if type(z)!=int or z<(0 if zero else 2):raise ValueError('Messwert fehlt oder zu klein')
    return I(max(0,z-1)*(B//10**8),(z+1)*(B//10**8))
def part(x,m,y):
    # Aus drei q-Proben in äquidistanten Winkeln, ohne einen Impuls der Zeitrotoren.
    s=x+y
    a=(4*m*m-2*(x*x+y*y))/(s*s)
    if not 0<a.a<=a.b<B//2:raise ValueError('Krümmung oder gültiger Ast nicht gesichert')
    # Rückwärts ausgewertete alternierende Teilsumme bis Index 39.
    low=ONE/79
    for k in range(38,-1,-1):low=ONE/(2*k+1)-a*low
    # Der Fehler ist kleiner als 2^-40 / 81.
    return 2*(low+I(0,(ONE/(81*2**40)).b))/s
def measure(row):
    if set(row)!={'Lauf','Start','Ende','Weg','Feld','Rad','Frei'} or row['Weg']not in ('8-9','9-10'):
        raise ValueError('Datensatz')
    if not all(type(row[k])==str and row[k] for k in ['Lauf','Start','Ende']) or row['Start']==row['Ende']:
        raise ValueError('Kennung')
    if row['Rad']is None or row['Frei']is None:return None
    q=list(map(sample,row['Rad']))
    if len(q)!=7:raise ValueError('Sieben q-Proben erforderlich')
    left,right=[sample(z,True)for z in row['Frei']]
    t=left/q[0]+right/q[-1]+sum(part(*q[j:j+3])for j in [0,2,4])
    return sample(row['Feld'])/t
if __name__=='__main__':
    try:
        z=measure(json.load(sys.stdin))
        print(json.dumps({'Intervall_1e-24':None if z is None else z.pack(24)}))
    except (ValueError,ArithmeticError)as e:sys.exit('Fehler · '+str(e))
