import json,random,sys
from pptx import Presentation
from pptx.util import Emu
from lxml import etree
A='a/';m=json.load(open(A+'meta.json'))
PX=6350
prs=Presentation();prs.slide_width=Emu(1920*PX);prs.slide_height=Emu(1080*PX)
NSP='http://schemas.openxmlformats.org/presentationml/2006/main'
def E(v):return Emu(int(round(v*PX)))
class T:
    def __init__(s):s.i=4;s.items=[]
    def nid(s):s.i+=1;return s.i
def tgt(sp):return f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl>'
def setvis(t,sp,val='visible',delay=0):
    return f'<p:set><p:cBhvr><p:cTn id="{t.nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{delay}"/></p:stCondLst></p:cTn>{tgt(sp)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="{val}"/></p:to></p:set>'
def fx(t,sp,dur,filt='fade',tr='in'):
    return f'<p:animEffect transition="{tr}" filter="{filt}"><p:cBhvr><p:cTn id="{t.nid()}" dur="{dur}"/>{tgt(sp)}</p:cBhvr></p:animEffect>'
def anim(t,sp,attr,vals,dur,ease='decel="100000"'):
    tav=''.join(f'<p:tav tm="{tm}"><p:val><p:strVal val="{v}"/></p:val></p:tav>' for tm,v in vals)
    return f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{t.nid()}" dur="{dur}" {ease} fill="hold"/>{tgt(sp)}<p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst>{tav}</p:tavLst></p:anim>'
def par(t,cls,pid,sub,delay,inner,extra=''):
    return f'<p:par><p:cTn id="{t.nid()}" presetID="{pid}" presetClass="{cls}" presetSubtype="{sub}" fill="hold" {extra} nodeType="withEffect"><p:stCondLst><p:cond delay="{int(delay)}"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>'
def entr(t,sp,kind,delay,dur=None):
    if kind=='fade':return par(t,'entr',10,0,delay,setvis(t,sp)+fx(t,sp,dur or 1600))
    if kind in('up','word','num'):
        d=dur or {'up':1300,'word':1300,'num':2400}[kind];off={'up':.05,'word':.045,'num':.06}[kind]
        return par(t,'entr',42,0,delay,setvis(t,sp)+fx(t,sp,int(d*.8))+anim(t,sp,'ppt_x',[(0,'#ppt_x'),(100000,'#ppt_x')],d)+anim(t,sp,'ppt_y',[(0,f'#ppt_y+{off}'),(100000,'#ppt_y')],d))
    if kind=='left':
        d=dur or 1300;return par(t,'entr',42,0,delay,setvis(t,sp)+fx(t,sp,int(d*.8))+anim(t,sp,'ppt_x',[(0,'#ppt_x-0.03'),(100000,'#ppt_x')],d)+anim(t,sp,'ppt_y',[(0,'#ppt_y'),(100000,'#ppt_y')],d))
    if kind in('zoom','logo'):
        d=dur or 1500;s=.85 if kind=='zoom' else .5
        return par(t,'entr',53,16,delay,setvis(t,sp)+anim(t,sp,'ppt_w',[(0,f'#ppt_w*{s}'),(100000,'#ppt_w')],d)+anim(t,sp,'ppt_h',[(0,f'#ppt_h*{s}'),(100000,'#ppt_h')],d)+fx(t,sp,int(d*.7)))
    if kind.startswith('wipe'):
        f={'wipeL':('left',8),'wipeD':('down',4),'wipeU':('up',1)}[kind]
        return par(t,'entr',22,f[1],delay,setvis(t,sp)+fx(t,sp,dur or 1800,f'wipe({f[0]})'))
    if kind=='wheel':return par(t,'entr',21,1,delay,setvis(t,sp)+fx(t,sp,dur or 2600,'wheel(1)'))
    raise Exception(kind)
def exitfade(t,sp,delay,dur):
    return par(t,'exit',10,0,delay,fx(t,sp,dur,'fade','out')+setvis(t,sp,'hidden',dur-1))
def hide_now(t,sp,delay):return par(t,'exit',1,0,delay,setvis(t,sp,'hidden'))
def show_now(t,sp,delay):return par(t,'entr',1,0,delay,setvis(t,sp))
def rot(t,sp,delay,deg,dur,rev=False,ease=''):
    ex='repeatCount="indefinite"'+(' autoRev="1"' if rev else '')
    return par(t,'emph',8,0,delay,f'<p:animRot by="{int(deg*60000)}"><p:cBhvr><p:cTn id="{t.nid()}" dur="{dur}" {ease} fill="hold"/>{tgt(sp)}<p:attrNameLst><p:attrName>r</p:attrName></p:attrNameLst></p:cBhvr></p:animRot>',ex)
def motion(t,sp,delay,path,dur,rev=False,ease=''):
    ex='repeatCount="indefinite"'+(' autoRev="1"' if rev else '')
    return par(t,'path',0,0,delay,f'<p:animMotion origin="layout" path="{path}" pathEditMode="relative" ptsTypes=""><p:cBhvr><p:cTn id="{t.nid()}" dur="{dur}" {ease} fill="hold"/>{tgt(sp)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion>',ex)
def scale(t,sp,delay,pct,dur):
    return par(t,'emph',6,0,delay,f'<p:animScale><p:cBhvr><p:cTn id="{t.nid()}" dur="{dur}" accel="100000" fill="hold"/>{tgt(sp)}</p:cBhvr><p:by x="{pct*1000}" y="{pct*1000}"/></p:animScale>')
def finish(slide,effects,trans,adv=None):
    inner=''.join(effects).replace('nodeType="withEffect"','nodeType="afterEffect"',1)
    xml=f'''<p:timing xmlns:p="{NSP}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}</p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'''
    advx=f' advTm="{adv}"' if adv else ''
    tr=etree.fromstring(f'<p:transition xmlns:p="{NSP}" spd="slow"{advx}>{trans}</p:transition>')
    el=slide._element;el.append(tr);el.append(etree.fromstring(xml))
def pic(s,f,x,y,w,h):return s.shapes.add_picture(A+f,E(x),E(y),E(w),E(h))

rnd=random.Random(7)
# ---------- Intro ----------
s=prs.slides.add_slide(prs.slide_layouts[6]);t=T();fxl=[]
pic(s,'introbg.jpg',0,0,1920,1080)
W=302;H=W*182/140;x=960-W/2;y=500-H*0.55
body=pic(s,'i_body.png',x,y,W,H);dot=pic(s,'i_dot.png',x,y,W,H);full=pic(s,'i_full.png',x,y,W,H)
from PIL import Image
wi=Image.open(A+'i_wm.png');ww=wi.width/2;wh=wi.height/2
wm=pic(s,'i_wm.png',960-ww/2,y+H+10,ww,wh)
red=pic(s,'i_red.jpg',0,0,1920,1080);fl=pic(s,'i_flash.jpg',0,0,1920,1080)
B,D,F,WM,R,FL=[p.shape_id for p in (body,dot,full,wm,red,fl)]
fxl+=[entr(t,B,'wipeU',300,1150),
 par(t,'entr',42,0,1000,setvis(t,D)+fx(t,D,300)+anim(t,D,'ppt_x',[(0,'#ppt_x'),(100000,'#ppt_x')],640)+anim(t,D,'ppt_y',[(0,'#ppt_y-0.1'),(62000,'#ppt_y'),(82000,'#ppt_y-0.008'),(100000,'#ppt_y')],640,'')),
 entr(t,WM,'up',2000,1000),exitfade(t,WM,3150,500),
 show_now(t,F,3300),hide_now(t,B,3320),hide_now(t,D,3320),scale(t,F,3350,7000,1200),
 entr(t,R,'fade',4250,300),entr(t,FL,'fade',5050,360)]
finish(s,fxl,'<p:fade/>',adv=5500)

# ---------- Folien ----------
for S in m['slides']:
    n=S['n'];s=prs.slides.add_slide(prs.slide_layouts[6]);t=T();fxl=[]
    pic(s,f'bg{n}.jpg',0,0,1920,1080)
    if 'rings' in S:
        r=S['rings'];sh=pic(s,f'rings{n}.png',r['x'],r['y'],r['w'],r['h'])
        fxl+=[entr(t,sh.shape_id,'fade',0,2200),rot(t,sh.shape_id,0,360,240000)]
    if 'fern' in S:
        f=S['fern'];sh=pic(s,f'fern{n}.png',f['x'],f['y'],f['w'],f['h'])
        big=n in(1,12)
        fxl+=[entr(t,sh.shape_id,'wipeD' if big else 'fade',200,3200 if big else 1800),rot(t,sh.shape_id,3500 if big else 1800,1.2,5000,True,'accel="50000" decel="50000"')]
    # Goldstaub
    for k in range(16):
        sz=rnd.uniform(14,40);x=rnd.uniform(80,1840);y=rnd.uniform(80,1000)
        sh=pic(s,'mote.png',x,y,sz,sz);dl=rnd.uniform(0,2000)
        fxl+=[entr(t,sh.shape_id,'fade',dl,1800),motion(t,sh.shape_id,dl,f'M 0 0 L {rnd.uniform(-.015,.015):.4f} {-rnd.uniform(.04,.1):.4f} E',int(rnd.uniform(5000,11000)),True,'accel="50000" decel="50000"')]
    # fallende Blätter
    for k in range(3):
        sz=rnd.uniform(26,44);x=rnd.uniform(150,1750)
        sh=pic(s,'leaf.png',x,-60,sz,sz);dl=rnd.uniform(0,9000);d=int(rnd.uniform(16000,24000))
        dx=rnd.uniform(-.08,.08)
        fxl+=[motion(t,sh.shape_id,dl,f'M 0 0 C {dx:.3f} 0.35 {-dx:.3f} 0.7 {dx/2:.3f} 1.12 E',d),rot(t,sh.shape_id,dl,360*rnd.choice([-1,1]),int(d/2.2))]
    st=pic(s,f'static{n}.png',0,0,1920,1080);fxl.append(entr(t,st.shape_id,'fade',150,1400))
    for e in S['els']:
        sh=pic(s,e['f'],e['x'],e['y'],e['w'],e['h']);sp=sh.shape_id;d=e['d']+150
        if e['kind']=='spin':fxl+=[entr(t,sp,'fade',0,2000),rot(t,sp,0,360,60000)]
        else:fxl.append(entr(t,sp,e['kind'],d))
    finish(s,fxl,'<p:fade/>')
prs.save(sys.argv[1]);print('ok')
