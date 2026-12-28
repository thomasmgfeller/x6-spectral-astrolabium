// SPDX-License-Identifier: Apache-2.0
const {detect}=require('./signal.js')
// 16 stems on a tree. Each replay counts as another reception.
for(const [name,burst,shift] of [['Basis',0,0],['Stoss',37,0],['Drift',0,2],['Beide',37,2],['Ersatz',0,0]]){
  const packets=Array.from({length:512},(_,i)=> {
    const ids=Array.from({length:30+i%8},(_,j)=>j%30)
    if (name==='Ersatz' && i===192) ids[29]=0
    return ids.length+(i===192?burst:0)+(i>=256?shift:0)
  })
  console.log(name,JSON.stringify(detect(packets).events))
}
