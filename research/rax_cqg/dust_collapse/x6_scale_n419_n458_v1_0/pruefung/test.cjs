// SPDX-License-Identifier: Apache-2.0
// Full predecessor sets. The numeric node indices are for reporting only.
const A=68.5,L=280576/531,v=1.1302535815693235,l=1.6546779384267403,x=1/64
const check=(b,m='check')=>{if(!b)throw Error(m)}
const sum=a=>a.reduce((s,t)=>s+t,0)
const rnd=t=>+t.toFixed(7)
function root(f,a,b){
 check(f(a)<0&&f(b)>0)
 for(let j=0;j<70;j++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m}
 return (a+b)/2
}
function yf(i,j){
 const u=34.5-2*(i+j),w=36.5-i*i-j*j-2*x*(i+j)-x*x
 return root(t=>9*t*(36.5+(t-x)**2-9*t*t+8*((t+i-1)**2+(t+j-1)**2))-2*u-x*w,x,.25)
}
const y=yf(3,3),H=A+2*((.25-y)**2-9*(.25-x)**2+1)
const T=16*(v*(A+(v-.25)**2-18*(v-y)**2+32*(v-x)**2-16*v*v)-.25*H)
const p=root(t=>t*(A+6*t*t)-T,1,6)
function model(){
 const names=[],time=[],past=[],R=[],mass=[],S=[],pins=[]
 function layer(par){
  let anc=new Set(par)
  for(let u of par)for(let i of past[u])anc.add(i)
  let n=new Map([...anc].map(i=>[i,0]))
  for(let u of anc)for(let i of past[u])n.set(i,n.get(i)+1)
  return [anc,[...n].filter(([i,k])=>k<4).map(([i,k])=>[i,[1,-9,16,-8][k]])]
 }
 function add(name,t,par=[],fixed=false){
  let [anc,terms]=layer(par),j=time.length
  check(par.every(u=>time[u]<t))
  let m=A+sum(terms.map(([i,c])=>c*(t-time[i])**2)),b=fixed?L/8:m
  names.push(name);time.push(t);past.push(anc);mass.push(m);R.push(0)
  let w=b/L
  S.push(1024*(w-1/8)**2-.5*w*(19+1062/137*(m-A)))
  for(let [i,c] of terms){let h=b*c*(t-time[i]);R[i]+=h;R[j]-=h}
  return j
 }
 function stem(delta){
  let z=[]
  for(let t of [-14.25,-13,-12,-11,-10])z=[add('C',t,z,t< -10)]
  function arm(){let a=[z[0]];for(let k=1;k<=9;k++)a.push(add('arm',k-10,[a[k-1]]));return a}
  let a=arm(),b=arm()
  function triple(i,j){
   let e=add('e',0,[a[10-i],b[10-j]]),f=add('f',x,[e])
   return [e,add('g',yf(i,j),[f])]
  }
  for(let k=0;k<2;k++)for(let u of [[5,2],[4,4],[4,1],[2,5],[2,2],[1,4]])triple(...u)
  let m=Array.from({length:6},()=>triple(3,3)),r=[]
  for(let j=0;j<6;j+=2){
   let h=add('h',.25,[m[j][1],m[j+1][1]])
   let q=add('q',1.7,[0,1].map(()=>add('l',l,[add('k',v,[h])])))
   r.push(add('r',1.8+(j===0?delta:0),[q]))
  }
  pins.push([add('p',p,m.map(t=>t[0])),...r])
 }
 return {names,time,past,R,mass,S,pins,stem,layer,add}
}
function run(mask,t,count=1){
 const g=model();g.stem(0);g.stem(0)
 let before=g.R.slice(),par=g.pins.flat().filter((_,i)=>mask>>i&1)
 for(let i=0;i<count;i++)g.add('X',t,par)
 let m=g.mass[198]??0,dx=g.S[198]??0
 check(Math.abs(sum(g.R))<1e-7)
 if(count)check(Math.abs(dx-(16-1024*(m/L)**2))<1e-8)
 const changes=[]
 for(let j=0;j<g.R.length;j++){
  const prev=before[j]??0
  if(Math.abs(g.R[j]-prev)>1e-8)changes.push([j,g.names[j],rnd(prev),rnd(g.R[j]-prev),rnd(g.R[j])])
 }
 return {mask,t,count,m:rnd(m),w:rnd(m/L),dS:rnd(dx*count),peak:rnd(Math.max(...g.R.map(Math.abs))),changes}
}
function survey(){
 const g=model();g.stem(0);g.stem(0)
 const rows=[]
 for(let mask=1;mask<256;mask++){
  const par=g.pins.flat().filter((_,i)=>mask>>i&1)
  const terms=g.layer(par)[1]
  const c=sum(terms.map(a=>a[1])),b=sum(terms.map(([i,a])=>a*g.time[i]))
  const mass=t=>A+sum(terms.map(([i,a])=>a*(t-g.time[i])**2))
  let t=c?b/c:null
  let free=t!==null&&t>p&&mass(t)>0&&mass(t)<L
  if(!c)check(Math.abs(b)>1e-7)
  let changed=terms.filter(([i])=>i%99<77).length
  const m=mass(4.8)
  rows.push([mask,par.length,c,rnd(b),t===null?null:rnd(t),free,changed,rnd(m),m>0&&m<L,t>p?rnd(mass(t)):null])
 }
 return rows
}
function symmetry(){
 function perms(a){return a.length?a.flatMap(x=>perms(a.filter(y=>x!==y)).map(p=>[x,...p])):[[]]}
 const rows=[]
 for(let k=3;k<=6;k++){
  const v=Array.from({length:k},(_,i)=>i),group=perms(v)
  const pairs=v.flatMap(a=>v.filter(b=>b>a).map(b=>[a,b]))
  const fixed=c=>{
   const h=group.filter(p=>v.every(i=>c[i]===c[p[i]]))
   const n=pairs.filter(([i,j])=>h.every(p=>(p[i]===i&&p[j]===j)||(p[i]===j&&p[j]===i))).length
   const m=[0,1,2].map(x=>c.filter(y=>y===x).length)
   const s=m.filter(t=>t===1).length
   check(n===m.filter(t=>t===2).length+s*(s-1)/2)
   return n
  }
  const hist=[0,0,0,0]
  for(let z=0;z<3**k;z++)hist[fixed(v.map(i=>Math.floor(z/3**i)%3))]++
  const bias=group.filter(p=>p[0]>1||p[1]>1).length
  const extra=[0,1,2].map(m=>fixed(v.map(i=>Number(i<m))))
  check(!extra[0]&&bias*pairs.length===(pairs.length-1)*group.length)
  rows.push({k,bias,extra,hist})
 }
 return rows
}
function cross(){
 const n=1000000000n,A=68500000000n,p=[4695647901n,4695647902n],v=[1130253581n,1130253582n],ell=[1654677938n,1654677939n],z=[p,[1800000000n,1800000000n],[1700000000n,1700000000n],ell,v],c=[1n,3n,-27n,96n,-48n]
 const sum=a=>a.reduce((s,t)=>s+t,0n),rows=[]
 for(let a of [1n,2n]){
  const at=(t,i)=>{
   const u=z.map(([l,h],j)=>t-((c[j]>0n)===(i===0)?h:l))
   const m=A*n+a*sum(c.map((b,j)=>b*u[j]*u[j]))
   return [m,a*m*sum(c.map((b,j)=>b*u[j]))]
  }
  const [l,h]=a===1n?[6037346690n,6037346710n]:[4904788920n,4904788940n]
  check(at(p[1],0)[1]>0n && at(l,1)[1]<25000n*n**3n && at(h,0)[1]>25000n*n**3n)
  for(const t of [4800000000n,5480000000n,5500000000n]){
   const [m,L]=at(t,0),[M,H]=at(t,1)
   check(0n<m && M*531n<280576n*n*n)
   rows.push([Number(a),Number(t),Number(L/n**3n),Number(H/n**3n)+1])
  }
 }
 return rows
}
function multiple(){
 const rows=[]
 for(let a=0;a<=4;a++)for(let b=0;b<=4;b++)for(let j=0;j<=3;j++){
  const g=model();g.stem(0);g.stem(0)
  for(let [n,par] of [[a,g.pins[0]],[b,g.pins[1]],[j,g.pins.flat()]])
   for(let i=0;i<n;i++)g.add('X',4.8,par)
  const peak=Math.max(...g.R.map(Math.abs))
  rows.push([a,b,j,rnd(sum(g.S.slice(198))),rnd(peak),peak<=25000])
 }
 check(rows.filter(r=>r[5]).sort((a,b)=>a[3]-b[3])[0].slice(0,3).join()==='2,2,1')
 return rows
}
function read(s,e,mode,t){
 const g=model()
 g.stem(s===0?e:0);g.stem(s===1?e:0)
 const rec=g.pins[1-s],before=g.R.slice()
 const X=g.add('X',4.8,mode?g.pins.flat():rec)
 const par=[X]
 if(mode!==1)par.push(g.add('D',4.8,rec))
 const Y=g.add('Y',t,par)
 const peak=Math.max(...g.R.map(Math.abs)),m=g.mass[Y]
 if(mode!==1){
  check(g.mass.every(z=>z>0&&z<L))
  check((peak<25000)===(mode!==0||t<5))
  check(Math.abs(sum(g.R))<1e-7)
 }
 return {s,e,mode,t,m:rnd(m),w:rnd(m/L),peak:rnd(peak),newR:g.R.slice(198).map(rnd),
   past:g.R.slice(0,198).flatMap((z,i)=>Math.abs(z-before[i])>1e-9?[[i,rnd(before[i]),rnd(z-before[i]),rnd(z)]]:[])}
}
function reader(){
 const bare=read(0,0,1,4.81).m,out=[]
 check(bare<0)
 for(let s of [0,1])for(let mode of [0,2])for(let t of [4.81,5.1]){
  const o=read(s,0,mode,t)
  for(let e of [0,.001,-.001]){
   const z=read(s,e,mode,t)
   check(Math.abs(z.m-o.m-(mode?9*e*(2*(t-1.8)-e):0))<2e-7)
   out.push(z)
  }
 }
 return {bare,out}
}
function alarms(detect){
 const a=[]
 for(let [peak,drift] of [[0,0],[.001,0],[0,.00005],[.001,.00005]]){
  const series=Array.from({length:512},(_,i)=>{
   const e=(i===192?peak:0)+(i>=256?drift:0)
   return .001*(i%8-3.5)+9*e*(6.02-e)
  })
  a.push(detect(series).events.map(u=>[u.type,u.start,u.end]))
 }
 return a
}
function compute(detect){
 const r=survey(),z=(1.8-9*1.7+32*l-16*v)/8
 const stationary=r.filter(t=>!(t[0]&17)&&t[0]!==238).map(t=>run(t[0],z))
 check(stationary.every(t=>t.peak<25000&&t.w>0&&t.w<1&&!t.changes.some(u=>u[0]===198)))
 check(!r.some(t=>t[5])&&r.filter(t=>t[8]).length===80)
 const jitter=[]
 for(const t of [4.799,4.8,4.801]){
  const cases=r.filter(row=>row[8]).map(row=>run(row[0],t)).sort((a,b)=>a.dS-b.dS)
  check(cases.every(q=>q.peak<25000&&q.w>0&&q.w<1))
  jitter.push([t,cases[0].mask,cases[0].dS,cases[1].dS])
 }
 return {jitter,at48:r.filter(row=>row[8]).map(row=>run(row[0],4.8)),p:rnd(p),z:rnd(z),r,stationary,baseline:run(0,4.8,0),
 cases:[4.8,5.48,5.5].flatMap(t=>[15,240,255].map(i=>run(i,t))),
 multiple:multiple(),cross:cross(),symmetry:symmetry(),reader:reader(),alarms:alarms(detect)}
}
if(typeof require==='function'&&require.main===module)
 console.log(JSON.stringify(compute(require('./signal.js').detect)))
