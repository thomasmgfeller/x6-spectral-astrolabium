// SPDX-License-Identifier: Apache-2.0
const {detect}=require('./signal.js')
for(const test of ['Kontrolle','Impuls','Pegel','Beide']){
  const data=Array.from({length:512},(_,i)=>120+i%8+
    ((test==='Impuls'||test==='Beide')&&i===192?40:0)+
    ((test==='Pegel'||test==='Beide')&&i>=256?2:0))
  console.log(test,JSON.stringify(detect(data).events))
}
