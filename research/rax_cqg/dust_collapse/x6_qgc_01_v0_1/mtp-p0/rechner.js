"use strict";
const byId=k=>document.getElementById(k);
function update(){
  const a=Number(byId("angle").value),phi=a*Math.PI/180,mode=byId("model").selectedIndex;
  let x=0,y=-Math.sin(phi),z=Math.cos(phi);
  if(mode===1)y=-y;
  if(mode===2)y=0;
  if(mode===3){x=-y;y=0}
  if(mode===4)x=y=z=0;
  const f=v=>Math.abs(v)<0.00005?"0,0000":v.toFixed(4).replace(".",",");
  const q=[0,1].map(j=>{let v=Number(byId("e"+j).value);byId("e"+j+"out").textContent=v+" %";return v/100});
  byId("degrees").textContent=a+"°";
  let p=(1+z)/2,c0=q[0]*p,c1=q[1]*(1-p);
  byId("result").innerHTML='<div class="readouts">'+[["X",x],["Y",y],["Z",z],["p₀",p]].map(([k,v])=>'<span>'+k+' <b>'+f(v)+'</b></span>').join("")+'</div><p>Z-Auslese &nbsp;·&nbsp; nur 0 &nbsp;<b>'+f(c0)+'</b> &nbsp; nur 1 &nbsp;<b>'+f(c1)+'</b> &nbsp; leer &nbsp;<b>'+f(1-c0-c1)+'</b></p><p>Port 0 unter Einzelklicks &nbsp;<b>'+(c0+c1>1e-15?f(c0/(c0+c1)):"nicht definiert")+'</b></p>';
}
document.querySelector(".live").style.display="block";
document.querySelectorAll("select,input").forEach(el=>el.addEventListener("input",update));
for(const id of ["reset","demo"])byId(id).onclick=()=>{byId("angle").value=90;byId("model").selectedIndex=0;byId("e0").value=id==="demo"?20:100;byId("e1").value=id==="demo"?80:100;update()};
update();
