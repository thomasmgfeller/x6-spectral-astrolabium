// SPDX-License-Identifier: Apache-2.0
// Post hoc reference warnings. Never revise AR alarms or eligibility.
(function(root){
  'use strict';
  function check(values,baseline,analysis){
    const warnings=[];
    const empty={warnings,kurtosis:null};
    if (!analysis || !analysis.ok || analysis.baseline!==baseline ||
        !Number.isInteger(baseline) || baseline<512 || !values || baseline>values.length ||
        !Number.isFinite(analysis.center) || !Number.isFinite(analysis.phi) ||
        !Number.isFinite(analysis.innovationScale) || analysis.innovationScale<=0) return empty;
    if (analysis.phi>0.75) warnings.push('Stark positive Abhängigkeit. Schwache Pegeländerungen können unentdeckt bleiben.');
    const z=new Float64Array(baseline-1);
    let total=0;
    for(let j=1;j<baseline;j++){
      // Rescale before subtracting the predictor. Reconstruct untrimmed innovations.
      const y=(values[j]-analysis.center)/analysis.innovationScale;
      const x=(values[j-1]-analysis.center)/analysis.innovationScale;
      z[j-1]=y-analysis.phi*x;
      total+=z[j-1];
    }
    const mean=total/z.length;
    let s2=0,s4=0;
    for(const y of z){
      const square=(y-mean)**2;
      s2+=square;
      s4+=square*square;
    }
    const kurtosis=z.length*s4/(s2*s2);
    if (!Number.isFinite(kurtosis)){
      warnings.push('Die Kurtosis der Referenz ist nicht auswertbar.');
      return empty;
    }
    if(kurtosis>3+3.5*Math.sqrt(24/z.length)){
      warnings.push('Hohe Kurtosis der Referenzinnovationen. Seltene grosse Rauschwerte können Impulse vortäuschen.');
    }
    return {warnings,kurtosis};
  }
  const api=Object.freeze({check});
  if (typeof module==='object' && module.exports) module.exports=api;
  else root.X6Caution=api;
})(globalThis);
