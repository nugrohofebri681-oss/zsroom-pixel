"""Copy every letter from the original ZsRoom into site/surat, with the few changes an artifact frame needs."""
import re,shutil,sys
from pathlib import Path
SRC=Path(sys.argv[1]);OUT=Path(__file__).parent.parent/'site/surat';OUT.mkdir(exist_ok=True)
# localStorage can be missing in a sandboxed frame; "ready" tells the laptop that the page opened.
SHIM="""<script>try{localStorage.setItem('_t','1');localStorage.removeItem('_t')}catch{for(const n of['localStorage','sessionStorage']){const m=new Map();Object.defineProperty(window,n,{configurable:true,value:{getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>[...m.keys()][i]??null,get length(){return m.size}}})}}
if(parent!==window){parent.postMessage('zila-pc:ready','*');addEventListener('keydown',e=>{if(e.key==='Escape')parent.postMessage('zila-pc:close','*')})}</script>"""
ASK="""<script>function zsAsk(text,input){return new Promise(r=>{const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99999;display:grid;place-items:center;background:#0008;padding:20px';const c=document.createElement('form');c.style.cssText='background:#fff;color:#333;border-radius:18px;padding:22px;width:min(320px,100%);display:grid;gap:14px;font:16px/1.4 inherit;text-align:center';const p=document.createElement('p');p.textContent=text;p.style.margin=0;c.append(p);let i;if(input){i=document.createElement('input');i.inputMode='numeric';i.autocomplete='off';i.setAttribute('aria-label',text);i.style.cssText='font-size:16px;padding:10px;border:1px solid #ccc;border-radius:10px;text-align:center';c.append(i)}const b=document.createElement('div');b.style.cssText='display:flex;gap:10px;justify-content:center';for(const[t,v]of[['batal',0],['oke',1]]){const k=document.createElement('button');k.type=v?'submit':'button';k.textContent=t;k.style.cssText='min-height:44px;padding:0 22px;border:0;border-radius:12px;background:'+(v?'#ff8fab':'#eee')+';color:'+(v?'#fff':'#444');if(!v)k.onclick=()=>{d.remove();r(input?null:false)};b.append(k)}c.append(b);c.onsubmit=e=>{e.preventDefault();d.remove();r(input?i.value:true)};d.append(c);document.body.append(d);(i||b.lastChild).focus()})}</script>"""
def sub(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a));return s.replace(a,b)
for f in sorted(SRC.glob('surat/*.html')):
    s=f.read_text();m=re.search(r'<head[^>]*>',s);assert m,f.name
    k=re.search(r'<meta[^>]*charset[^>]*>',s);e=(k or m).end();s=s[:e]+SHIM+s[e:]
    if f.stem=='special-delivery': s=sub(s,'../assets/surat/special-delivery-video.mp4','special-delivery-video.mp4')
    if f.stem=='kangen-dari-febri':
        a=s.index("doneBtn.addEventListener('click',()=>{");b=s.index('});\n})();',a)
        s=s[:a]+"doneBtn.addEventListener('click',()=>{doneBtn.textContent='makasih udah baca, sayangg 🤍';if(parent!==window)setTimeout(()=>parent.postMessage('zila-pc:close','*'),1100);"+s[b:]
    if f.stem=='sayang-os':
        s=sub(s,'function clickVersionEgg()','async function clickVersionEgg()');s=sub(s,'prompt("Enter Developer Backdoor Code:")','await zsAsk("Enter Developer Backdoor Code:",true)')
        s=sub(s,'function cheatResetData() { if(confirm(','async function cheatResetData() { if(await zsAsk(');s=sub(s,'localStorage.clear(); sessionStorage.clear();',"for(const k of Object.keys(localStorage))if(!k.startsWith('zsroom-pixel'))localStorage.removeItem(k); sessionStorage.clear();")
        s=sub(s,'</body>',ASK+'</body>')
    if f.stem=='dengan-pace-kamu-sendiri': s=sub(s,'</body>','<style>#print{display:none!important}</style></body>')  # printing is blocked in the frame
    (OUT/f.name).write_text(s);print(f.name,len(s))
shutil.copy(SRC/'assets/media-surat/special-delivery-video.mp4',OUT)
if len(sys.argv)>2: shutil.copy(sys.argv[2],OUT/'film-zila.mp4')
