function normalize(s){return s.toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]+/g,' ').trim()}
function matchSkills(query,rows){
 const text=' '+normalize(query)+' ';
 return rows.map(row=>{
  const hits=new Set(row.terms.map(normalize).filter(t=>t&&text.includes(' '+t+(t.length<4?' ':''))));
  return {row,score:hits.size}
 }).filter(x=>x.score).sort((a,b)=>b.score-a.score).slice(0,4).map(x=>x.row)
}
if(typeof module!=='undefined')module.exports=matchSkills;
