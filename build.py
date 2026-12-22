"""Regenerates README.md and assets/. Put your photo (avatar.jpg or avatar.png) next to this file."""
import os,base64,math,io,glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BG,BG2,BL,CY,VI,TX,MU,BD,W='#0D1117','#0B1018','#58A6FF','#39D5D8','#BC8CFF','#AAB4C3','#718096','#253247','#F0F4FA'
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"; SANS="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
CSS='''.ty{animation:ty 1s steps(24) both}@keyframes ty{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.in{animation:in .6s ease-out both}@keyframes in{from{opacity:0}}
.bl{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.pu{animation:pu 3s ease-in-out infinite}@keyframes pu{50%{opacity:.25}}
.sw{animation:sw 6s linear infinite}@keyframes sw{to{transform:rotate(360deg)}}
.wv{animation:wv 9s linear infinite}@keyframes wv{to{transform:translateX(-120px)}}
.fl{stroke-dasharray:5 9;animation:fl 2.4s linear infinite}@keyframes fl{to{stroke-dashoffset:-28}}
.gl{opacity:0;animation:gl 7s steps(1) infinite}.g2{animation-name:g2}
@keyframes gl{92%{opacity:.8;transform:translate(-4px,0)}94%{opacity:.5;transform:translate(3px,1px)}96%{opacity:0}}
@keyframes g2{92%{opacity:.8;transform:translate(4px,0)}94%{opacity:.5;transform:translate(-3px,-1px)}96%{opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.mo{display:none}}'''
def t(x,y,s,size=13,fill=TX,f=MONO,extra=''):
    s=s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
def box(x,y,w,h,stroke=BD,fill=BG2,r=10,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def dot(x,y,c,r=3,cls='pu',d=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" class="{cls}" style="animation-delay:{d}s"/>'
def path(d,c,cls='',w=1.5,extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" class="{cls}" {extra}/>'
def move(d,c,dur,begin=0): return f'<circle r="3" fill="{c}" class="mo"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}"/></circle>'
def save(name,w,h,body):
    os.makedirs('assets',exist_ok=True)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{CSS}</style>{box(.5,.5,w-1,h-1,fill=BG,r=14)}{body}</svg>'
    open(f'assets/{name}.svg','wb').write(svg.encode('ascii','xmlcharrefreplace'))

def load_photo():
    found=[f for f in sorted(glob.glob('avatar*')) if f.lower().endswith(('.png','.jpg','.jpeg','.webp'))]
    if not found: print('NO PHOTO FOUND: put avatar.jpg or avatar.png in',os.getcwd()); return None
    raw=open(found[0],'rb').read()
    mime='jpeg' if raw[:2]==b'\xff\xd8' else 'webp' if raw[8:12]==b'WEBP' else 'png'
    try:
        from PIL import Image,ImageOps
        im=ImageOps.fit(ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB'),(200,200))
        out=io.BytesIO(); im.save(out,'JPEG',quality=88); raw,mime=out.getvalue(),'jpeg'
    except ImportError: print('Tip: "pip install pillow" shrinks your photo automatically')
    print('Using photo:',found[0])
    return f'data:image/{mime};base64,'+base64.b64encode(raw).decode()
PHOTO=load_photo()

def identity(w,compact):
    s=t(28,40,'ENGINEERING / 01',12,CY,extra='letter-spacing="2"')+path(f'M180 36H{w-28}',BD)
    if PHOTO:
        av=f'<clipPath id="c"><circle cx="66" cy="112" r="36"/></clipPath><image x="30" y="76" width="72" height="72" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)" href="{PHOTO}"/>'
    else: av=t(66,110,'PHOTO',10,MU,extra='text-anchor="middle"')+t(66,123,'placeholder',8,MU,extra='text-anchor="middle"')
    s+=av+f'<circle cx="66" cy="112" r="39" fill="none" stroke="{BL}" stroke-dasharray="60 12"/>'
    size=58 if compact else 80
    name=lambda c,cl: t(122,112+size*.35,'BHAVY',size,c,SANS,f'font-weight="800" letter-spacing="5" class="{cl}"')
    s+=name(CY,'gl')+name(VI,'gl g2')+name(W,'')
    sub=['Full Stack Developer | AI/ML Engineer |','Systems Builder'] 
    y=196
    for i,l in enumerate(sub): s+=t(28,y,l,17 if compact else 22,W,SANS,f'font-weight="600" class="ty" style="animation-delay:{.3+i}s"');y+=28
    intro=['I design and build intelligent applications,','scalable backend systems and software that','solves real-world problems.']
    y+=10
    for l in intro: s+=t(28,y,l,15 if compact else 17,TX,SANS);y+=25
    x,y=28,y+14
    for i,tag in enumerate(['AI / ML','Backend Engineering','Computer Vision','Full Stack','Agentic AI','System Design','DevOps & Cloud']):
        tw=len(tag)*7.4+22
        if x+tw>w-20: x,y=28,y+38
        c=[BL,CY,VI][i%3]
        extra='stroke-opacity=".6"'
        s+=f'<g class="in" style="animation-delay:{1.6+i*.25}s">{box(x,y,tw,28,c,r=14,extra=extra)}{t(x+11,y+18,tag,12,W)}</g>'
        x+=tw+9
    return s,y+28

def console(w):
    s=box(0,0,w,600,'#31507A',r=14)+t(14,24,'COMMAND CENTRE',12,W,extra='letter-spacing="1.5"')+dot(w-18,20,CY)+path(f'M0 38H{w}',BD)
    lines=['$ whoami','> Bhavy','$ ls','> engineering/  projects/','\u00a0\u00a0experiments/  systems/','$ cat profile.txt','> Full Stack Developer','> AI/ML Engineer','> Systems Builder','$ git status','> Building something new...']
    y,d=62,.5
    for l in lines:
        cmd=l[0]=='$'; dur=.9 if cmd else .25
        s+=t(16,y,l,13,CY if cmd else W,extra=f'class="ty" style="animation-delay:{d}s;animation-duration:{dur}s;animation-timing-function:steps({len(l)})"');y+=21;d+=dur+(.25 if cmd else .1)
    s+=f'<rect x="16" y="{y-11}" width="8" height="14" fill="{CY}" class="bl"/>'+path(f'M0 {y+14}H{w}',BD)
    top=y+22; cx,cy=80,top+74
    s+=t(14,top+4,'SIGNAL RADAR',10,MU)
    for r in (20,40,60): s+=f'<circle cx="{cx}" cy="{cy+4}" r="{r}" fill="none" stroke="{BD}"/>'
    s+=f'<g transform="translate({cx} {cy+4})"><g class="sw"><path d="M0 0L60 0A60 60 0 0 0 46 -38Z" fill="{CY}" opacity=".18"/>{path("M0 0H60",CY)}</g></g>'
    for i,(a,b) in enumerate([(-25,-20),(30,12),(-8,38)]): s+=dot(cx+a,cy+4+b,VI,3,d=i)
    for i,(k,v,c) in enumerate([('AI MODULE','ACTIVE',CY),('BACKEND','READY',BL),('SYSTEMS','ONLINE',CY),('BUILD','IN PROGRESS',VI),('SIGNAL','STABLE',BL)]):
        yy=top+12+i*28; s+=dot(160,yy-4,c,d=i*.6)+t(170,yy,k,10,TX)+t(w-14,yy,v,10,c,extra='text-anchor="end"')+path(f'M170 {yy+7}H{w-14}',BD,w=2)+path(f'M170 {yy+7}h{[120,135,145,85,128][i]}',c,'pu',2)
    g=top+154
    s+=path(f'M0 {g}H{w}',BD)+t(14,g+18,'ENGINEERING PULSE',10,MU)
    pts=' L'.join(f'{x} {g+60-[0,8,-4,22,-18,6,14,-10,2,-6,10,0][(x//10)%12]}' for x in range(30,w+140,10))
    s+=f'<clipPath id="a"><rect x="30" y="{g+26}" width="{w-44}" height="66"/></clipPath><g clip-path="url(#a)">{path("M"+pts,BL,"wv",2)}</g>'
    for i,v in enumerate((100,50,0)): s+=t(8,g+40+i*22,str(v),8,MU)
    return s,g+98

def hero(name,w,h,mob):
    cw=w-40 if mob else 340
    idn,bottom=identity(w if mob else 640,mob)
    con,ch=console(cw); con=con.replace('height="600"',f'height="{ch}"')
    cx,cy=(20,bottom+24) if mob else (640,20)
    h=cy+ch+74 if mob else max(cy+ch+20,h)
    s=idn+f'<g transform="translate({cx} {cy})">{con}</g>'
    s+=path(f'M28 {h-54}H{w-28 if mob else 610}',BD)+t(28,h-26,'Always building. Always evolving.',15,VI,extra='font-style="italic"')
    s+=path(f'M10 24V10H24M{w-24} {h-10}H{w-10}V{h-24}',BL)
    save(name,w,h,s)
hero('hero',1000,540,False); hero('hero-mobile',420,0,True)

D=[('AI & Machine Learning',VI,['Machine Learning · Deep Learning','NLP · LLMs · Agentic AI · RAG','PyTorch · Scikit-learn']),
('Backend Engineering',BL,['Python · Java · Django · DRF','FastAPI · Node.js · REST APIs','WebSockets · Microservices']),
('Computer Vision',CY,['Image Processing · OpenCV','Object Detection','Classification · Segmentation']),
('Full Stack Development',BL,['JavaScript · React · Next.js','HTML · CSS · Frontend','Responsive Interfaces']),
('DevOps & Cloud',CY,['Docker · Linux · Bash','GitHub Actions · CI/CD','AWS · Deployment']),
('System Design & Eng.',VI,['Architecture · Database Design','PostgreSQL · MySQL · MongoDB','Redis · API Design · Testing'])]
ICON=['M0 8L8 0L16 8L8 16Z M8 0V16','M0 1H16V6H0Z M0 10H16V15H0Z','M0 8Q8 -3 16 8Q8 19 0 8M6 8h4','M5 2L0 8L5 14M11 2L16 8L11 14','M3 13a4 4 0 0 1 1-8a5 5 0 0 1 9 2a3 3 0 0 1 0 6Z','M5 0h6v5H5ZM0 11h6v5H0ZM10 11h6v5h-6ZM8 5v3M3 11V8h10v3']
def card(x,y,w,i):
    n,c,ls=D[i]; s=box(x,y,w,132,c,extra='stroke-opacity=".45"')+path(ICON[i],c,extra=f'transform="translate({x+14} {y+16})"')+t(x+40,y+29,n,15,W,SANS,'font-weight="600"')+dot(x+w-14,y+14,c,d=i*.5)
    for k,l in enumerate(ls): s+=t(x+14,y+62+k*24,l,12.5,extra=f'class="in" style="animation-delay:{.3+i*.2+k*.4}s"')
    return s
def core(x,y): return f'<circle cx="{x}" cy="{y}" r="74" fill="none" stroke="{BD}"/><g transform="translate({x} {y})"><circle r="62" fill="none" stroke="{CY}" stroke-width="2" stroke-dasharray="90 40" class="sw" style="animation-duration:18s"/></g><circle cx="{x}" cy="{y}" r="50" fill="{BG2}" stroke="{VI}" class="pu"/>'+t(x,y+6,'BHAVY',19,W,SANS,'text-anchor="middle" font-weight="800" letter-spacing="2"')
s=''
for i in range(6):
    left=i<3; row=i%3; y=20+row*160; ex=330 if left else 670; sx=438 if left else 562; d=f'M{sx} {240+(row-1)*40}C{(sx+ex)/2} {240+(row-1)*40} {(sx+ex)/2} {y+66} {ex} {y+66}'
    c=D[i][1]; s+=path(d,BD)+path(d,c,'fl')+move(d,c,4,i*.7)+card(20 if left else 670,y,310,i)
save('ecosystem',1000,492,s+core(500,240))
s=core(210,96)+path('M136 96H16V'+str(196+5*148+66),BD)
for i in range(6):
    y=196+i*148; s+=path(f'M16 {y+66}H40',D[i][1],'fl')+card(40,y,364,i)
save('ecosystem-mobile',420,196+6*148,s+move(f'M136 96H16V{196+5*148+66}',CY,9))

def proj(name,body,label): save(name,400,160,body+t(14,22,label,10,MU))
s=''
for i,(n,c) in enumerate(zip(['ISSUE','EVIDENCE','DIAGNOSIS','ACTION','RESOLVED'],[BL,CY,VI,CY,BL])):
    x=42+i*79
    if i<4: s+=path(f'M{x+14} 80H{x+65}',c,'fl')
    s+=f'<circle cx="{x}" cy="80" r="14" fill="{BG2}" stroke="{c}"/>'+dot(x,80,c,5,d=i*.5)+t(x,116,n,10,W,extra='text-anchor="middle"')
proj('galaxy-guardian',s+move('M42 80H358',W,5),'DIAGNOSTIC FLOW')
s=''
for i,(n,c) in enumerate([('DETECT',BL),('EVIDENCE',CY),('APPROVE',VI),('VERIFY',CY)]):
    x=14+i*98
    if i<3: s+=path(f'M{x+78} 68H{x+98}',c,'fl')
    s+=box(x,52,78,32,c)+t(x+39,72,n,10,W,extra='text-anchor="middle"')+dot(x+39,96,c,d=i*.7)
s+=path('M347 100V122H53V100',BD)+move('M347 100V122H53V100',W,5)+t(200,144,'hash-bound human approval',10,MU,extra='text-anchor="middle"')
proj('opspilot',s,'INCIDENT CONTROL LOOP')
s=box(14,36,232,108)
for i,h in enumerate([30,42,36,55,48,66,60,74,58,70]): x=28+i*21; s+=path(f'M{x} {132-h}v{h*.55}',CY if i%3 else VI,w=8)
s+=path('M28 112L70 96L112 92L154 72L196 76L217 62',BL,'fl',2)
for i,n in enumerate(['market','news','agents']): y=40+i*38; s+=path(f'M246 90L286 {y+14}',VI,'fl')+box(286,y,100,28)+t(336,y+18,n,11,W,extra='text-anchor="middle"')
proj('market-intelligence',s,'MARKET ANALYSIS PREVIEW')
s=box(14,34,372,112)+path('M230 46L366 58L350 134L214 122Z',VI,'fl',2)
for i,(x,y,c,n) in enumerate([(44,62,CY,'person 01'),(132,80,BL,'vehicle 02'),(262,72,VI,'ALERT')]):
    w,h=(34,58) if i!=1 else (62,36)
    s+=f'<g>{box(x,y,w,h,c,"none",3)}{t(x,y-5,n,9,c)}<animateTransform attributeName="transform" type="translate" values="0 0;{14-i*9} {i*3};0 0" dur="{5+i}s" repeatCount="indefinite"/></g>'
s+=path('M16 40H384',CY,'pu',1,'opacity=".6"')
proj('ibvap',s,'PERIMETER ANALYTICS PREVIEW')

def contact(name,w,h,mob):
    cx=w/2; s=''
    for r,d in ((26,0),(26,1),(26,2)):
        s+=f'<circle cx="{cx}" cy="52" r="{r}" fill="none" stroke="{CY}" class="mo"><animate attributeName="r" values="14;48" dur="3s" begin="{d}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="3s" begin="{d}s" repeatCount="indefinite"/></circle>'
    for k in (-1,1):
        for j in (-1,0,1):
            p=f'M{cx+k*18} 52C{cx+k*w*.18} 52 {cx+k*w*.25} {52+j*30} {cx+k*(w/2-24)} {52+j*30}'
            s+=path(p,BD)+move(p,[CY,BL,VI][j+1],3.5+j*.5,(j+1)*.6)
    s+=dot(cx,52,CY,9)
    s+=t(cx,132,'Get in touch',26 if mob else 32,W,SANS,'text-anchor="middle" font-weight="800"')
    lines=['Have a role, a product idea or a hard','engineering problem in mind?',"Let's talk about what you're building."] if mob else ['Have a role, a product idea or a hard engineering problem in mind?',"Let's talk about what you're building."]
    for i,l in enumerate(lines): s+=t(cx,160+i*22,l,14,TX,SANS,f'text-anchor="middle" class="in" style="animation-delay:{.3+i*.5}s"')
    s+=path(f'M24 {h-14}H{w-24}',BL,'fl',2)
    save(name,w,h,s)
contact('contact',1000,215,False); contact('contact-mobile',420,235,True)

for i,(n,label,value,c) in enumerate([('linkedin','LinkedIn','linkedin.com/in/bhavym',BL),('email','Email','bhavyb1234@gmail.com',CY),('portfolio','Portfolio','bhavy.web.app',VI),('github','GitHub','github.com/Bhavy-official',BL)]):
    s=path('M14 1H386',c,'fl',2)+f'<circle cx="42" cy="48" r="20" fill="none" stroke="{c}" stroke-dasharray="40 12"/>'+dot(42,48,c,6,d=i*.6)
    s+=t(78,42,label,18,W,SANS,'font-weight="700"')+t(78,66,value,14,TX)+path('M362 42l8 8l-8 8',c,'pu',2)
    save('link-'+n,400,96,s)

for old in ('opswatch','qr-checkin','contact-signal'):
    if os.path.exists(f'assets/{old}.svg'): os.remove(f'assets/{old}.svg')

def pic(n,alt): return f'<picture>\n  <source media="(max-width: 700px)" srcset="./assets/{n}-mobile.svg">\n  <img src="./assets/{n}.svg" width="100%" alt="{alt}">\n</picture>'
def cell(img,title,cat,desc,stack):
    return f'<td width="50%" valign="top">\n<img src="./assets/{img}.svg" width="100%" alt="{title} visual">\n<h3>{title}</h3>\n<sub>{cat}</sub>\n<p>{desc}</p>\n<p><code>{stack}</code></p>\n</td>'
cells=[cell('galaxy-guardian','Galaxy Guardian','AI troubleshooting engine','Turns vague Samsung Galaxy complaints into grounded, safety-ordered troubleshooting plans with Settings deeplinks. An LLM proposes; deterministic code verifies.','Python · FastAPI · FAISS · BM25 · React · Gemini'),
cell('opspilot','OpsPilot','AI site reliability engineering','Evidence-driven incident investigation and controlled remediation, with hash-bound human approval and sandbox-verified fixes. Runs in an isolated simulation environment.','Python · FastAPI · LangGraph · Next.js · PostgreSQL · Redis · Docker'),
cell('market-intelligence','Market Intelligence Platform','AI research platform · In development','Designed to bring market data, technical indicators, news intelligence and specialised AI agents into one research workflow.','Multi-agent research · Technical indicators · News analysis · Voice'),
cell('ibvap','IBVAP','Computer vision · Prototype','Intelligent Border Video Analytics Platform: real-time detection, multi-object tracking, facial recognition and virtual-fence intrusion alerts.','PyTorch · YOLOv8 · ByteTrack · ArcFace · FastAPI · React')]
def link(n,url,alt): return f'<a href="{url}"><img src="./assets/link-{n}.svg" width="49%" alt="{alt}"></a>'
open('README.md','w',encoding='utf-8').write(f'''{pic("hero","BHAVY: Full Stack Developer, AI/ML Engineer, Systems Builder. I design and build intelligent applications, scalable backend systems and software that solves real-world problems. Always building. Always evolving.")}

<br>

---

<sub><code>ENGINEERING ECOSYSTEM / 02</code></sub>

## WHAT I DO / WHAT I WORK WITH

{pic("ecosystem","; ".join(n+": "+", ".join(l).replace(" · ",", ") for n,c,l in D))}

<br>

---

<sub><code>PROJECT ARCHIVE / 03</code></sub>

## SELECTED BUILDS

<table>
<tr>
{cells[0]}
{cells[1]}
</tr>
<tr>
{cells[2]}
{cells[3]}
</tr>
</table>

<br>

---

<sub><code>OPEN CHANNEL / 04</code></sub>

## LET'S CONNECT

{pic("contact","Get in touch. Have a role, a product idea or a hard engineering problem in mind? Let's talk about what you're building.")}

<p align="center">
{link("linkedin","https://www.linkedin.com/in/bhavym/","LinkedIn: bhavym")}
{link("email","mailto:bhavyb1234@gmail.com","Email: bhavyb1234@gmail.com")}
{link("portfolio","https://bhavy.web.app","Portfolio: bhavy.web.app")}
{link("github","https://github.com/Bhavy-official","GitHub: Bhavy-official")}
</p>

<p align="center"><em>Always building. Always evolving.</em><br><sub>© BHAVY / ENGINEERING PORTFOLIO</sub></p>
''')

import glob,xml.dom.minidom
for f in glob.glob('assets/*.svg'): xml.dom.minidom.parse(f)
print('OK: all SVG files are valid')
print('README and assets written to',os.getcwd())
