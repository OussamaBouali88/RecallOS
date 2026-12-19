from pathlib import Path
import re,json,base64
s=Path('work/app').read_text()
s=s.replace('category.innerHTML=cats',"""function predict(){
let samples=['meeting notes client project team work deadline design business roadmap','idea build create app startup concept experiment','family home travel trip shopping friends personal holiday','study course learn research lesson reading book tutorial']
let tokens=new Set(words(nameBox.value+' '+bodyBox.value))
// Rank by cosine similarity of distinct words. The note length is common to
// every score, so only matched words and the collection vocabulary size matter.
let scores=samples.map((sample,c)=>{
 let vocabulary=new Set(words(sample+' '+data.filter(d=>d.c===c).map(d=>d.t+' '+d.b).join(' ')))
 let matches=0
 for(let word of tokens)if(vocabulary.has(word))matches++
 return matches/Math.sqrt(vocabulary.size)
})
let best=Math.max(...scores)
return best>0?scores.indexOf(best):0} // Default to Work when nothing matches.
nameBox.oninput=bodyBox.oninput=()=>category.options[0].text='Auto · '+cats[predict()]
category.innerHTML='<option>Auto</option>'+cats""").replace('d?.c??Math.max(0,mode-3)','d?d.c+1:Math.max(0,mode-2);category.options[0].text="Auto"').replace('c:category.selectedIndex,','c:category.selectedIndex?category.selectedIndex-1:predict(),')
def icon(n):return Path('work/node_modules/lucide-static/icons/'+n+'.svg').read_text()
s=re.sub('ICON([a-z-]+)',lambda m:icon(m[1]),s).replace('ICONS',json.dumps({x:icon(x) for x in 'star house layers users lightbulb notebook book-open'.split()})).replace('FONT',base64.b64encode(next(Path('work/node_modules').rglob('inter-latin-wght-normal.woff2')).read_bytes()).decode())
for p in ['lucide-static','@fontsource-variable/inter']:
 s+='<!--'+next(Path('work/node_modules/'+p).glob('LICENSE*')).read_text()+'-->'
Path('docs/index.html').write_text(s)
