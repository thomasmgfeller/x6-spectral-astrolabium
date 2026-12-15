# SPDX-License-Identifier: Apache-2.0
"""Ganzzahlige Zweitprüfung der sieben Terme und der direkten Schnittvariation."""
from fractions import Fraction as Q

def source(data):
    def integer(y):return round(Q(y)*10**20)
    def mid(y):return integer((Q(y[0])+Q(y[1]))/2)
    rows=[]
    for z in data['Kontrolle']['checks']:
        s=data['Strom'][z['key']]
        rows.append([z['n'],int(z['control']=='PASS'),*map(mid,s['terms']),mid(z['read']),mid(z['cut'])])
    def red(z):
        f,g,d=zip(*[[mid(b)for b in row]for row in z['rows']],strict=True)
        return [mid(z['length']),mid(z['current']),mid(z['B']),*f,*g,*d]
    a,b=[red(data['Kontrolle']['original'][str(i)]) for i in (25,26)]
    return """-- SPDX-License-Identifier: Apache-2.0
import Mathlib.Data.Int.Basic
namespace X6Strom.Zahlen
set_option maxRecDepth 20000
set_option maxHeartbeats 9000000

/-- N, Zulässigkeit und Mittelwerte mal 10^20, auf ganze Zahlen gerundet. -/
def rows : List (List ℤ) := [
"""+',\n'.join('  '+str(t) for t in rows)+"""]

def ok : List ℤ → Bool
  | [n,s,a,b,c,p,q,r,t,x,y] =>
    let v := a+b+c+p+q+r+t+x
    decide ((n=25 ∨ n=26) ∧ (s=0 ∨ s=1) ∧
      -5 ≤ v ∧ v ≤ 5 ∧ -2 ≤ x-y ∧ x-y ≤ 2)
  | _ => false

theorem checks : rows.length = 52 ∧ rows.all ok = true ∧
    (rows.filter (fun r => r[1]? == some 0)).length = 12 := by
  decide +kernel

def first : List ℤ := """+str(a)+"""
def second : List ℤ := """+str(b)+"""

def test : List ℤ → Bool
  | [l,c,r,f,g,h,u,v,w,x,y,z] =>
    decide (l < 7*10^20 ∧ 0 < c+r ∧ r < -201*10^17 ∧
      (f-u)*x < 0 ∧ (g-v)*y < 0 ∧ (h-w)*z < 0 ∧
      (g*w-h*v)*x+(h*u-f*w)*y+(f*v-g*u)*z < -12*10^58)
  | _ => false

theorem references : test first = true ∧ test second = true ∧
    first[0]! > second[0]! ∧ second[1]! - first[1]! > 7034*10^13 := by
  decide +kernel
end X6Strom.Zahlen
"""
