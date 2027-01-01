// Pull the conversations straight out of the original ZsRoom so the words stay exactly as written there.
const fs=require('fs'),s=fs.readFileSync(process.argv[2]+'/index.html','utf8');
const grab=(a,b)=>{const i=s.indexOf(a);if(i<0)throw a;const j=s.indexOf(b,i);return s.slice(i,j+b.length)};
const td=(who,text)=>[who,text],ctx={};
new Function('o',"const td=(w,t)=>[w,t];const tz=t=>td('Zila',t),tf=t=>td('Febri',t),tn=t=>td('Narasi',t);"+grab('const togetherTopics={','\n};')+grab('const csTopics={','\n};')+'o.t=togetherTopics;o.c=csTopics;')(ctx);
const siap=new Function('return '+grab("{name:'Siap-siap dulu'","end:'makeup'}"))();
const calls=[...s.matchAll(/\.\.\.csLines\('call',\[\n([\s\S]*?)\n\]\),\n(\{who:'Zila',scene:'call',text:[\s\S]*?\}),\n(\{who:'Zila',scene:'call',variant[\s\S]*?\}\}),\n(\{who:'Febri',scene:'call',variant[\s\S]*?\}\}),/g)].map(m=>{const f=x=>new Function('return '+x)();const q=f(m[2]);return{lines:f('['+m[1]+']').filter(l=>l[0]!=='Narasi'),ask:q.text,options:q.options,zila:f(m[3]).variant.texts,febri:f(m[4]).variant.texts}});
if(calls.length!==2)throw calls.length;
const who={Zila:'zila',Febri:'febri',Narasi:''},L=a=>a.map(([w,t])=>[who[w],t]),T=(n,a)=>({n,l:L(a)});
const {t,c}=ctx,C=(n,x)=>({n,l:L(x.lines),ask:x.ask,options:x.options,zila:x.zila,febri:x.febri});
const out={telpon:[T(c.kangen.name,c.kangen.pairs),C('Kalau aku ke Jogja..',calls[0]),C('Pengen ke pantai',calls[1]),T(c.besok.name,c.besok.pairs),T(c.cerita.name,c.cerita.pairs),T(siap.name,siap.lines)],
 bareng:[T(t.kangen.name,t.kangen.lines),T(t.capek.name,t.capek.lines),T(t.diem.name,t.diem.lines),T(t.goda.name,t.goda.lines),T(t.cerita.name,t.cerita.lines),T(c.capek.name,c.capek.pairs),T(c.diem.name,c.diem.pairs),T(c.goda.name,c.goda.pairs),T(t.besok.name,t.besok.lines)]};
const q=x=>"'"+x.replace(/\\/g,'\\\\').replace(/'/g,"\\'")+"'",A=a=>'['+a.map(q).join(', ')+']';
const P=x=>`  { n: ${q(x.n)}, l: [\n${x.l.map(l=>'    '+A(l)).join(',\n')}]${x.ask?`,\n    ask: ${q(x.ask)}, options: ${A(x.options)},\n    zila: ${A(x.zila)},\n    febri: ${A(x.febri)}`:''} }`;
fs.writeFileSync(__dirname+'/../site/talks.js',`'use strict';\n/* Conversations from the original ZsRoom: [speaker, line]. */\nconst TALKS = {\n${Object.entries(out).map(([k,v])=>` ${k}: [\n${v.map(P).join(',\n')}]`).join(',\n')}\n};\n`);
console.log(Object.entries(out).map(([k,v])=>k+': '+v.map(x=>x.n+' '+x.l.length).join(' | ')).join('\n'));
