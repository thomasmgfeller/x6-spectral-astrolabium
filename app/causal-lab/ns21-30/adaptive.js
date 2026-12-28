// SPDX-License-Identifier: Apache-2.0
// NS21–23. Frozen origin, causal change guard, explicit gaps and local AR refits.
(function(root,make) {
  'use strict';
  if (typeof module==='object' && module.exports) module.exports=make(require('../ns11-20/ar.js'));
  else root.X6Adaptive=make(root.X6AR);
})(globalThis,function(reference) {
  'use strict';
  const windows=Object.freeze([64,96,160,192,256]);
  const version='1.0.0';
  const cut=x=>Math.max(-3.5,Math.min(3.5,x));
  // Fit with a free intercept for *noise identification only*. A constant
  // physical shift must not become the new origin of the level detector.
  function fit(a,end,m) {
    const start=end-m+1, n=m-1;
    let mx=0,my=0;
    for(let i=start+1;i<=end;i++){mx+=a[i-1];my+=a[i];}
    mx/=n; my/=n;
    let xx=0,xy=0,yy=0;
    for(let i=start+1;i<=end;i++){
      const x=a[i-1]-mx, y=a[i]-my;
      xx+=x*x;xy+=x*y;yy+=y*y;
    }
    const p=xy/xx, variance=(yy-p*xy)/n;
    if(!(variance>0 && Number.isFinite(variance)))return null;
    return {n,mx,my,xx,p,variance};
  }
  // Twice the conditional Gaussian log-likelihood gain. Both fits remove
  // the intercept, the null model fixes the slope and innovation variance.
  function changed(a,i,m,phi,tau) {
    let xx=0,xy=0,yy=0;
    const w=phi < -0.3 ? 16 : (m===80 ? 80 : Math.min(m,64));
    for(let j=i;j>i-m;j-=w) {
      const f=fit(a,j,w);
      if(!f)return true;
      xx+=f.xx;xy+=f.xx*f.p;yy+=f.n*f.variance+f.xx*f.p**2;
    }
    const p=xy/xx,n=m*(w-1)/w;
    const ratio=(yy-xy*p)/(n*tau*tau);
    const gain=n*(ratio-1-Math.log(ratio))+xx*((phi-p)/tau)**2;
    return !(gain <= (m===16?30:20));
  }
  function kurtosis(v) {
    let avg=0;
    for(const x of v)avg+=x;
    avg/=v.length;
    let s2=0,s4=0;
    for(const x of v){const d=(x-avg)**2;s2+=d;s4+=d*d;}
    return v.length*s4/(s2*s2);
  }
  function refit(a,i) {
    const f=fit(a,i,160);
    if(!f)return null;
    // First-order finite-sample bias correction for an AR fit with intercept.
    const phi=f.p+(1+3*f.p)/f.n;
    const tau=Math.sqrt(f.variance*f.n/(f.n-2));
    if(Math.abs(phi)>.90 || !(tau>=1e-6 && tau<=1e6))return null;
    const residuals=[];
    for(let j=i-158;j<=i;j++){
      const z=(a[j]-f.my-phi*(a[j-1]-f.mx))/tau;
      if(Math.abs(z)>5.5)return null;
      residuals.push(z);
    }
    for(let k=1;k<=8;k++){
      let sum=0;
      for(let j=k;j<residuals.length;j++)sum+=residuals[j]*residuals[j-k];
      if(Math.abs(sum)>3.5*Math.sqrt(f.n))return null;
    }
    // Reject gross disagreement between the first and second half.
    if(changed(a,i-80,80,phi,tau)||changed(a,i,80,phi,tau))return null;
    return {phi,tau,k:kurtosis(residuals)};
  }
  function analyze(values,baseline=512) {
    const r={version,baseline,ok:false,reasons:[],center:null,scale:null,phi:null,
      innovationScale:null,diagnostics:null,events:[],masks:[],updates:[],stopAt:null,stopReason:null};
    function reject(msg){r.reasons.push(msg);return r;}
    function stop(i,msg){r.stopAt=i;r.stopReason=msg;return r;}
    if(!(Array.isArray(values)||(ArrayBuffer.isView(values)&&!(values instanceof DataView)))||
       !Number.isInteger(baseline)||baseline<512||values.length<baseline+128||values.length>100000)
      return reject('Mindestens 512 Referenzwerte und 128 Prüfwerte, insgesamt höchstens 100 000.');
    const b=baseline;
    // Run the previous reference checks using only the B actual reference
    // samples. Its API requires an additional 128 samples, whose output is
    // discarded. Padding contains no information from the monitoring period.
    const ref=Array.from(values.slice(0,b));
    const initial=reference.analyze(ref.concat(Array(128).fill(ref[b-1])),b);
    for(const key of ['center','scale','phi','innovationScale','reasons'])r[key]=initial[key];
    if(!initial.ok)return r;
    const y=new Float64Array(values.length), clean=new Float64Array(values.length);
    const z=new Float64Array(values.length), history=new Float64Array(values.length);
    const normalize=x=>(x-r.center)/r.scale;
    let phi=r.phi,tau=r.innovationScale/r.scale;
    const baseSE=tau/((1-phi)*Math.sqrt(b-1));
    const eps=[];
    for(let i=0;i<b;i++){
      y[i]=normalize(ref[i]);
      if(i)eps.push((y[i]-phi*y[i-1])/tau);
    }
    const k=kurtosis(eps);
    if(!Number.isFinite(k)||!(baseSE>0&&Number.isFinite(baseSE)))return reject('Referenz numerisch nicht auswertbar.');
    r.ok=true;
    let heavy=k>3+3.5*Math.sqrt(24/(b-1));
    r.diagnostics={...initial.diagnostics,kurtosis:k,heavy,finalPhi:phi,finalInnovationScale:r.innovationScale};
    let last={},origin=b,prev=y[b-1],mask=null;
    const sums=windows.map(w=>({w,sum:0}));
    function emit(kind,i,s,w){
      const score=Math.abs(s),direction=Math.sign(s),old=last[kind];
      if(!old||direction!==old.direction||i-old.end>(kind==='impulse'?1:9)){
        last[kind]={kind,direction,start:i,end:i,peak:i,score,window:w};
        r.events.push(last[kind]);
      }else{
        old.end=i;
        if(score>old.score)Object.assign(old,{score,peak:i,window:w});
      }
    }
    for(let i=b;i<values.length;i++){
      if(!Number.isFinite(values[i]))return stop(i,'Nicht endlicher Messwert.');
      y[i]=normalize(values[i]);
      if(!(Math.abs(y[i])<=1e100))return stop(i,'Numerischer Bereich überschritten. Messreihe umskalieren.');
      if(mask) {
        const count=i-mask.start;
        const f=count>=160&&count%16===0 ? refit(y,i-1):null;
        if(!f){mask.end=i;continue;}
        phi=f.phi; tau=f.tau;
        const innovationScale=tau*r.scale;
        if(!(innovationScale>0&&Number.isFinite(innovationScale)))return stop(i,'Neue Streuung numerisch nicht auswertbar.');
        heavy=heavy||f.k>3+3.5*Math.sqrt(24/159);
        r.updates.push({at:i,phi,innovationScale,kurtosis:f.k,heavy});
        r.diagnostics.finalPhi=phi;
        r.diagnostics.finalInnovationScale=innovationScale;
        origin=i; prev=y[i-1]; mask=null; last={};
        for(const w of sums)w.sum=0;
      }
      const n=i-origin+1, pred=prev*phi, e=(y[i]-pred)/tau;
      const penalty=4*Math.log(1+Math.floor((i-b)/1024));
      // Short scale guard only uses previous scores. Large isolated pulses
      // are excluded from the guard and the predictor feedback.
      let energy=0,sum=0;
      for(let j=Math.max(origin,i-24);j<i;j++){sum+=history[j];energy+=history[j]**2;}
      const inflation=Math.max(1,Math.sqrt(Math.max(0,energy-sum**2/Math.max(1,Math.min(n-1,24)))/40));
      const pulse=Math.abs(e)>=inflation*Math.sqrt((heavy ? 8.5 : (origin===b ? 5.65 : 6.1))**2+penalty);
      prev=clean[i]=pulse?pred:y[i];
      history[i]=pulse?0:Math.min(4,Math.max(-4,e));
      z[i]=pulse?0:cut(e);
      if(n%8===0 && [16,32,64,128,256].some(m=>n>=m&&changed(clean,i,m,phi,tau))){
        mask={start:i,end:i,reason:'Rauschmodell instabil. Neue Referenz für die Abhängigkeit und Streuung erforderlich.'};
        r.masks.push(mask);
        continue;
      }
      if(pulse)emit('impulse',i,e,1);
      let best=0,width=0;
      for(const box of sums){
        const w=box.w;
        box.sum+=z[i]-(n>w?z[i-w]:0);
        if(n<w)continue;
        const s=box.sum/Math.sqrt(w+(w*(1-phi)*baseSE/tau)**2);
        if(Math.abs(s)>Math.abs(best)){best=s;width=w;}
      }
      if(Math.abs(best)>=Math.sqrt((origin===b?4.55:4.9)**2+penalty))emit('level',i,best,width);
    }
    return r;
  }
  return Object.freeze({analyze,version,windows});
});
