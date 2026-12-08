const {chromium}=require('playwright');const fs=require('fs');
const OUT='/tmp/claude-0/s/137916845509/scratchpad/nat/a';fs.mkdirSync(OUT,{recursive:true});
const URL='file:///home/user/dashboard/praesentation-nachhaltigkeit/index.html';
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:2});
const p=await ctx.newPage();const meta={slides:[]};
await p.addInitScript(()=>{window.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=`
html:has(body.cap-t),body.cap-t,body.cap-t #viewport,body.cap-t #stage{background:transparent!important}
body.cap-t #glow,body.cap-t .vign,body.cap-t .grain,body.cap-t .frame,body.cap-t .frame2,body.cap-t .chrome,body.cap-t #dust,body.cap-t #veil,body.cap-t .navbtn{display:none!important}
body.cap-t #fern,body.cap-t #rings{visibility:hidden!important}
body.cap-t.show-fern #fern{visibility:visible!important}
body.cap-t.show-rings #rings{visibility:visible!important}
body.cap-t .slide{visibility:hidden!important}
body.cap-t.show-slide .slide.active{visibility:visible!important}
body.cap-t.show-slide .slide.active .captgt{visibility:hidden!important}
body.cap-t.one .slide.active .capone{visibility:visible!important}
body.cap-bg .slide,body.cap-bg #fern,body.cap-bg #rings,body.cap-bg #dust,body.cap-bg #veil,body.cap-bg .navbtn{visibility:hidden!important}
*{caret-color:transparent}`;document.head.append(s);});});
for(let n=1;n<=12;n++){
  await p.goto(URL+'?nointro#'+n);await p.reload();await p.waitForTimeout(n==1||n==12?8000:7000);
  // halt hover
  await p.mouse.move(5,5);
  const S={n,els:[]};
  // background
  await p.evaluate(()=>{document.body.className='ready cap-bg'});await p.waitForTimeout(100);
  await p.screenshot({path:`${OUT}/bg${n}.jpg`,type:'jpeg',quality:92});
  // fern & rings
  for(const L of ['fern','rings']){
    await p.evaluate(L=>{document.body.className='ready cap-t show-'+L},L);await p.waitForTimeout(80);
    const bb=await p.evaluate(L=>{const e=document.getElementById(L);const st=getComputedStyle(e);if(+st.opacity<0.01)return null;const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,o:+st.opacity}},L);
    if(!bb)continue;const x=Math.max(0,bb.x),y=Math.max(0,bb.y),x2=Math.min(1920,bb.x+bb.w),y2=Math.min(1080,bb.y+bb.h);
    if(x2-x<10||y2-y<10)continue;
    await p.screenshot({path:`${OUT}/${L}${n}.png`,omitBackground:true,clip:{x,y,width:x2-x,height:y2-y}});
    S[L]={x,y,w:x2-x,h:y2-y,full:bb};
  }
  // targets
  const tg=await p.evaluate(()=>{
    const sl=document.querySelector('.slide.active');
    let c=[...sl.querySelectorAll('.a,[data-split] .w,.draw,.sdg,.bignum,.rule,.s-end .logo,.halo,.orbit')];
    c=c.filter(e=>!c.some(o=>o!==e&&o.contains(e)));
    const ms=v=>{v=(v||'').trim();if(!v)return 0;return v.endsWith('ms')?parseFloat(v):parseFloat(v)*1000;};
    return c.map((e,k)=>{e.classList.add('captgt');e.dataset.capk=k;const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
      let kind='fade',d=ms(cs.getPropertyValue('--d'));
      const cl=e.classList;
      if(cl.contains('w')){kind='word';d+=(+getComputedStyle(e.firstElementChild).getPropertyValue('--i'))*85;}
      else if(cl.contains('sdg')){kind='up';d=500+(+cs.getPropertyValue('--k'))*65;}
      else if(cl.contains('bignum')){kind='num';d=0;}
      else if(cl.contains('rule')){kind='wipeL';d=1500;}
      else if(cl.contains('halo')||cl.contains('orbit')){kind='spin';d=0;}
      else if(cl.contains('logo')){kind='logo';d=300;}
      else if(cl.contains('lineSky')){kind='wipeL';}
      else if(cl.contains('sprig')){kind='wipeD';}
      else if(e.closest('.venn')&&e.tagName==='svg'){kind='wheel';}
      else if(cl.contains('up'))kind='up';else if(cl.contains('left'))kind='left';else if(cl.contains('zoom'))kind='zoom';else if(cl.contains('growy'))kind='wipeU';else if(cl.contains('fade'))kind='fade';
      return {k,kind,d,x:r.x,y:r.y,w:r.width,h:r.height};});});
  await p.evaluate(()=>{document.body.className='ready cap-t one'});
  for(const t of tg){
    await p.evaluate(k=>{document.querySelectorAll('.capone').forEach(e=>e.classList.remove('capone'));document.querySelector(`[data-capk="${k}"]`).classList.add('capone')},t.k);
    const pad=t.kind=='spin'?4:36;const x=Math.max(0,t.x-pad),y=Math.max(0,t.y-pad),x2=Math.min(1920,t.x+t.w+pad),y2=Math.min(1080,t.y+t.h+pad);
    if(x2-x<2||y2-y<2)continue;
    const f=`e${n}_${t.k}.png`;await p.screenshot({path:`${OUT}/${f}`,omitBackground:true,clip:{x,y,width:x2-x,height:y2-y}});
    S.els.push({...t,f,x,y,w:x2-x,h:y2-y});
  }
  await p.evaluate(()=>{document.body.className='ready cap-t show-slide'});await p.waitForTimeout(80);
  await p.screenshot({path:`${OUT}/static${n}.png`,omitBackground:true});
  meta.slides.push(S);console.log(n,S.els.length);
}
// Intro-Hintergrund
await p.goto(URL);await p.waitForTimeout(800);
await p.evaluate(()=>{document.querySelector('#intro .start').style.display='none'});
await p.screenshot({path:`${OUT}/introbg.jpg`,type:'jpeg',quality:92});
fs.writeFileSync(`${OUT}/meta.json`,JSON.stringify(meta,null,1));await b.close();})();
