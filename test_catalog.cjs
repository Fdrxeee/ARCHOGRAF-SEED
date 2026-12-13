const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm')
const root='docs/skills/',rows=require('./docs/skills/index.json').skills
const match=require('./docs/skills/match.js')
const tests=[
 ['Нарисуй интерфейс сайта','ui'],['Плакат и логотип','design'],['Исправь фото','image'],['Прочти скан PDF','pdf'],['Формулы в Excel','sheets'],['Сравни две сметы','cost'],['Собери презентацию','docs'],['Автоматизируй импорт','automation'],['Сверить счёт в PDF с Excel','cost pdf sheets'],['Подготовь презентацию по таблице','docs sheets'],['Привет!',''],['Давай поговорим о жизни','']]
for(const [q,expected] of tests)assert.equal(match(q,rows).map(x=>x.id).sort().join(' '),expected,q)
const cache={}
function element(){return {value:'',children:[],append(n){this.children.push(n)},replaceChildren(){this.children=[]}}}
const ctx={crypto,TextDecoder,matchSkills:match,document:{createElement:element,getElementById:id=>cache[id]??=element()},fetch:async p=>({json:()=>JSON.parse(fs.readFileSync(root+p)),arrayBuffer:()=>fs.readFileSync(root+p)})}
const js=fs.readFileSync(root+'index.html','utf8').split('<script>')[1].split('</script>')[0]
vm.runInNewContext(js,ctx).then(()=>{
assert.equal(cache.results.children.length,8)
cache.try.onclick();assert.equal(cache.results.children.length,3)
cache.clear.onclick();assert.equal(cache.results.children.length,8)
console.log('PASS 12 queries, digest verification, render, example and clear')
})