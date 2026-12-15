# SPDX-License-Identifier: Apache-2.0
"""Rekonstruktion der drei Zielspalten und der H/G-Hülle aus den Eingaben."""
from input_x6 import *
def inputs():
    with ZipFile(ARC) as z:
        raw=z.read('X6_Metrik/X6_Autonomie_Schritt_5_Pruefpaket.zip')
    for k in (5,4):
        with ZipFile(BytesIO(raw)) as z:
            raw=z.read(f'X6_Autonomie_Schritt_{k}/X6_Autonomie_Schritt_{k-1}_Pruefpaket.zip')
    with ZipFile(BytesIO(raw)) as z:
        data=json.loads(z.read('X6_Autonomie_Schritt_3/Daten/Robust.json'))['cuts']
    assert sorted((r['n'],r['series'])for r in data)==[(25,'G'),(25,'H'),(26,'G'),(26,'H')]
    cs={}
    masks=[]
    for n in [25,26]:
        x,c,mid,_=row(n)
        now={j:{i:int(v)for (i,b),v in c.items() if b==j and v}for j in [8,9,10]}
        assert all(c[i,j]==v==layer(len(mid[i,j]))for j in now for i,v in now[j].items())
        assert not cs or cs==now
        cs=now
        masks.append([sum(1<<i for (i,k)in c if k==j)for j in range(n)])
    ix=sorted(set().union(*cs.values())-{7,8,9})
    bounds={i:(min(r['bounds'][str(i)][0]for r in data)//10**15,
            -(-max(r['bounds'][str(i)][1]for r in data)//10**15))for i in ix}
    return cs,bounds,masks

def run():
    cs,bounds,masks=inputs()
    polys={}
    for j,cc in cs.items():
        a=b=0;d=(-1)**j*19*10**6
        for i,v in cc.items():
            v*=(-1)**j
            if i in [7,8,9]:
                a+=max(0,v)
                continue
            u=6990-bounds[i][int(v<0)]
            assert u>0
            a+=v;b+=2*v*u;d+=v*u*u
        assert a<0 and b<0 and d<-10**6*{8:102,9:95,10:55}[j]
        polys[str(j)]=[a*10**6,b*1000,d]
    return dict(masks=masks,intervals_1e3={str(i):list(q)for i,q in bounds.items()},
                coefficients={str(k):{str(i):v for i,v in r.items()}for k,r in cs.items()},
                signed_polynomials_descending_1e6=polys)
def source():
    cs,box,masks=inputs()
    r="""-- SPDX-License-Identifier: Apache-2.0
import X6Rand.Fortsetzung

/-! Die Ausgangszeilen enthalten keine der sechs Sonderkopplungen.
Die Masken und die nach aussen erweiterten Zeitintervalle für beide
Reihen und beide Zweige bei 18 sind aus dem Vorarchiv abgeleitet.
Die Herleitung aus der Vorstudie wird im Python-Volltest geprüft. -/
namespace X6Rand.Ausgang
open X6Rand.Variation X6Rand.Fortsetzung
noncomputable section
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
"""
    for i,m in enumerate(masks,25):r+=f'def masks{i} : List ℕ := {m}\n'
    r+="""
def before (n i j : ℕ) : Bool :=
  (((if n = 25 then masks25 else masks26)[j]?).getD 0).testBit i

def weight (n i j : ℕ) : ℤ :=
  if before n i j then
    let k := ((List.range n).filter fun v => before n i v && before n v j).length
    ([1,-9,16,-8] : List ℤ)[k]?.getD 0
  else 0

def OnColumns (n : ℕ) (c : ℕ → ℕ → ℝ) : Prop :=
  ∀ j ∈ [8,9,10], ∀ i < n, c i j = (weight n i j : ℝ)

structure Window (t : ℕ → ℝ) : Prop where
  l7 : 6.99 ≤ t 7
  l8 : t 7 ≤ t 8
  l9 : t 8 ≤ t 9
  l10 : t 9 ≤ t 10
"""
    for i,(l,h) in box.items():r+=f'  h{i} : {l}/1000 ≤ t {i} ∧ t {i} ≤ {h}/1000\n'
    r+="""
theorem expand {n j : ℕ} {c : ℕ → ℕ → ℝ} (h : OnColumns n c) (hj : j ∈ [8,9,10])
    (t : ℕ → ℝ) :
    F (Finset.range n) c t j = 19 +
      (((List.range n).map (fun i => (i,weight n i j))).map
        (fun z => (z.2 : ℝ) * (t j - t z.1)^2)).sum := by
  unfold F
  congr 1
  rw [List.map_map, ← List.sum_toFinset _ List.nodup_range, List.toFinset_range]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [Function.comp_apply, h j hj i (Finset.mem_range.mp hi)]

theorem high {a b z : ℝ} (h : a ≤ b) (e : b ≤ z) : (z-b)^2 ≤ (z-a)^2 :=
  pow_le_pow_left₀ (sub_nonneg.mpr e) (sub_le_sub_left h z) 2

variable {n : ℕ} {c : ℕ → ℕ → ℝ} {t : ℕ → ℝ}
"""
    for j,cc in cs.items():
        v={8:102,9:95,10:55}[j]
        z=f'F (Finset.range n) c t {j}'
        enum='['+', '.join(f'({i},{cc.get(i,0)})' for i in range(25))+']'
        expr='19'+''.join(f' + ({a}) * (t {j} - t {i})^2'for i,a in cc.items())
        r+=f"""
theorem row{j} (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (t : ℕ → ℝ) :
    {z} = {expr} := by
  rw [expand hc (by decide)]
  let pairs : List (ℕ × ℤ) := {enum}
  have data : (List.range n).map (fun i => (i,weight n i {j})) =
      (if n = 25 then pairs else pairs ++ [(25,0)]) := by
    rcases hn with rfl | rfl <;> decide +kernel
  rw [data]
  split <;> norm_num [pairs, List.sum_cons] <;> ring

theorem bound{j} (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t) :
    {z+' < -'+str(v) if j!=9 else str(v)+' < '+z} := by
  rw [row{j} hn hc]
  have l := p.l7
  have h := p.l8
  have k := p.l9
  have m := p.l10
  have a : 0 ≤ t {j}-6.99 := by linarith only [l,h,k,m]
"""
        used=['a',f'sq_nonneg (t {j} - 6.99)']
        for i,v0 in cc.items():
            v0*=(-1)**j
            if i in [7,8,9]:
                stmt=f'high (a := 6.99) (b := t {i}) (z := t {j}) (by linarith only [l,h,k,m]) (by linarith only [l,h,k,m])'if v0>0 else f'sq_nonneg (t {j} - t {i})'
            elif v0>0:
                stmt=f'high (z := t {j}) p.h{i}.1 (by linarith only [a,p.h{i}.2])'
            else:
                stmt=f'high (z := t {j}) p.h{i}.2 (by linarith only [a])'
            r+=f'  have e{i} := {stmt}\n'
            used.append(f'e{i}')
        r+='  linarith only ['+', '.join(used)+']\n'
    r+="""
/-- Starke Form. Auch die Variation mit konstanter Summe w₈+w₉ bleibt wirksam. -/
theorem transfer (hn : n = 25 ∨ n = 26) (hc : OnColumns n c) (p : Window t)
    {V : Finset ℕ} {d : ℕ → ℕ → ℝ} (hf : Future (Finset.range n) V c d) :
    F V d t 8 < -102 ∧ 95 < F V d t 9 ∧ F V d t 10 < -55 ∧
    197/2 < -F V d t 8 / 2 + F V d t 9 / 2 := by
  have h8 : 8 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  have h9 : 9 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  have h10 : 10 ∈ Finset.range n := by rcases hn with rfl | rfl <;> decide
  rw [old_equation hf t h8,old_equation hf t h9,old_equation hf t h10]
  exact ⟨bound8 hn hc p,bound9 hn hc p,bound10 hn hc p,
    by linarith only [bound8 hn hc p,bound9 hn hc p]⟩
/-- Eine einzige Zusatzvariable mit gleichgerichteten Empfindlichkeiten
kann die zwei erforderlichen Reaktionen nicht gleichzeitig kompensieren. -/
theorem one_readout {p q r s k : ℝ} (hp : 0 < p) (hq : q < 0) (h : 0 ≤ r*s) :
    ¬ (p + k*r = 0 ∧ q + k*s = 0) := by
  rintro ⟨a,b⟩
  have h1 : k*r = -p := by linarith only [a]
  have h2 : k*s = -q := by linarith only [b]
  have ok : 0 ≤ (k*r)*(k*s) := by
    rw [show k*r*(k*s) = k^2*(r*s) by ring]
    exact mul_nonneg (sq_nonneg k) h
  rw [h1,h2,neg_mul_neg] at ok
  exact (not_lt_of_ge ok) (mul_neg_of_pos_of_neg hp hq)
end
end X6Rand.Ausgang
"""
    return r
if __name__=='__main__':
    assert __debug__ and (BASE/'X6Rand/Ausgang.lean').read_text()==source()
    print(json.dumps(run(),sort_keys=True))
