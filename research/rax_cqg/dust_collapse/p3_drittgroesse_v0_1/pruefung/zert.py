# SPDX-License-Identifier: Apache-2.0
"""Zweitprüfung gerundeter Messdaten mit ganzzahligen Kernel-Ausdrücken."""
from fractions import Fraction as Q
def source(data):
    def mid(x):return round((Q(x[0])+Q(x[1]))*10**18/2)
    z=data['Pruefung'];p=data['Prognosen']
    trials=[];loads=[];ref={}
    for k,v in sorted(z['checks'].items()):
        cols=[[mid(t)for t in data['Impulse'][k][j]]for j in ('f','g','h')]
        trials.append([v['n'],int(v['control']=='PASS'),*sum(cols,[]),mid(v['contrast']),mid(p['base'][k]['contrast'][0])])
        if v['kind']=='Referenz':
            ref[v['n']]=[list(u)for u in zip(*cols,map(mid,v['target']),strict=True)]
    for n,items in sorted(z['loads'].items()):
        for tag,obs in sorted(items.items()):
            loads.append([int(n),int(tag=='F8-'),mid(p['loads'][n][tag]['contrast'][0]),mid(obs['contrast'])])
    def rows(ls):return ',\n'.join('  '+str(x)for x in ls)
    return """-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Int.Basic
namespace X6Drei.Zahlen
set_option maxRecDepth 20000
set_option maxHeartbeats 12000000

/-- Alle Mess- und Vergleichswerte sind gerundet und mit 10^18 skaliert. -/
def det (a b c d e f g h i : ℤ) : ℤ := a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g)
def cases52 : List (List ℤ) := [
"""+rows(trials)+"""]

def status : List ℤ → Bool
  | [n,r,a,b,c,d,e,f,g,h,i,x,y] =>
    decide ((n=25 ∨ n=26) ∧ (r=0 ∨ r=1) ∧
      det a b c d e f g h i < -53*10^51 ∧ -1 ≤ x-y ∧ x-y ≤ 1)
  | _ => false

theorem checks : cases52.length = 52 ∧ cases52.all status = true ∧
    (cases52.filter (fun r => r[1]? == some 0)).length = 12 := by
  decide +kernel

def loads : List (List ℤ) := [
"""+rows(loads)+"""]

def response : List ℤ → Bool
  | [n,r,x,y] => decide ((n=25 ∨ n=26) ∧ -1 ≤ x-y ∧ x-y ≤ 1 ∧
      ((r=1 ∧ x < -2*10^14) ∨ (r=0 ∧ x > 7*10^13)))
  | _ => false

theorem stimulated : loads.length = 28 ∧ loads.all response = true ∧
    (loads.filter (fun r => r[1]? == some 1)).length = 2 := by
  decide +kernel

/-- N25 alle drei Zeilen, N26 Ereignis 10. Spalten f, g, h und d. -/
def witness : List (List ℤ) := [
"""+rows(ref[25]+ref[26][2:])+"""]

def bound : List (List ℤ) → Bool
  | [[a,b,c,u],[d,e,f,v],[g,h,i,w],[j,k,l,z]] =>
    let A := det d e f g h i j k l
    let B := -(det a b c g h i j k l)
    let C := det a b c d e f j k l
    let D := -(det a b c d e f g h i)
    decide (A*a+B*d+C*g+D*j = 0 ∧ A*b+B*e+C*h+D*k = 0 ∧ A*c+B*f+C*i+D*l = 0 ∧
      A>0 ∧ B>0 ∧ C<0 ∧ D>0 ∧
      -(A*u+B*v+C*w+D*z) > 7689*10^13*(A+B-C+D))
  | _ => false

theorem lower_bound : bound witness = true := by
  decide +kernel
end X6Drei.Zahlen
"""
