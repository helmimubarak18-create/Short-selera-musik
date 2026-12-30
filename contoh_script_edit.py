# CONTOH (dari video sound horeg). Baca tekniknya, jangan jalankan mentah: path, timing, teks, dan posisi harus disesuaikan.
# ===== BAGIAN 1: render utama =====
import glob,subprocess,os,math,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageChops
R='/home/claude/r/';U='/mnt/user-data/uploads/';W,H,F=720,1280,25
def pick(d,s): return glob.glob(f'{R}{d}/*{s}*')[0]
def load(p,w=None,h=None):
    im=Image.open(p).convert('RGBA')
    if im.getextrema()[3][0]==255:
        m=im.convert('RGB')
        for c in [(0,0),(m.width-1,0),(0,m.height-1),(m.width-1,m.height-1)]:
            if sum(m.getpixel(c))>735: ImageDraw.floodfill(m,c,(255,0,255),thresh=18)
        a=np.array(m);al=np.where((a==(255,0,255)).all(2),0,255).astype(np.uint8);im.putalpha(Image.fromarray(al))
    im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
    if w: im=im.resize((w,im.height*w//im.width),Image.LANCZOS)
    elif h: im=im.resize((im.width*h//im.height,h),Image.LANCZOS)
    return im
# clips
def clip(n,path,vf):
    d=f'f/{n}';os.makedirs(d,exist_ok=True)
    if not os.listdir(d): subprocess.run(['ffmpeg','-v','error','-i',path,'-vf',vf+f',fps={F}','-q:v','3',d+'/%04d.jpg'],check=True)
    return sorted(glob.glob(d+'/*.jpg'))
def content(path,cutwm=False):
    r=subprocess.run(['ffmpeg','-i',path,'-vf','cropdetect=40:2:0','-f','null','-'],capture_output=True,text=True).stderr
    c=r.split('crop=')[-1].split()[0];w,h,x,y=map(int,c.split(':'))
    if cutwm: nh=int(h*.80)//2*2;nw=int(w*.9)//2*2;x+=(w-nw)//2;w,h=nw,nh
    return f'crop={w}:{h}:{x}:{y}'
FILL=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}'
MAIN=clip('main',U+'1000094144.mp4',FILL)
K1p=pick('Video kocak','AQPbF5');K=clip('k1',K1p,content(K1p)+','+FILL)
MEM={k:pick('Video meme',s) for k,s in dict(m4='051039',m7='233316',m25='zias',m22='eyebrow',m19='spiderman').items()}
MF={}
for k,p in MEM.items():
    wm='vlipsy' in p
    MF[k]=clip(k,p,content(p,wm)+f',scale={W}:-2')
def fr(l,t,loop=True):
    i=int(t*F);return Image.open(l[i%len(l) if loop else min(i,len(l)-1)]).convert('RGB')
paper=ImageOps.fit(Image.open(pick('Assets png','b5344109')).convert('RGB'),(W,H)).convert('RGBA')
spk=load(U+'1000094142.png',h=840);man=load(U+'1000094143.png',h=600);title=load(U+'1000094146.png',w=610)
arrow=load(pick('Icon penanda','1798554'),w=190)
ry=load(pick('Icon penanda','b568e277'),w=300);rr=load(pick('Icon penanda','ba088900'),w=300)
eq=load(pick('Icon penanda','1798270949'),w=700);note=load(pick('Icon penanda','1798270814'),h=70)
lg=Image.open(pick('Assets png','b82da37e')).convert('RGB');a=lg.convert('L').point(lambda v:min(255,int(v*1.2)));lg=lg.convert('RGBA');lg.putalpha(a);lg=lg.crop(a.point(lambda v:255 if v>40 else 0).getbbox())
wm=lg.resize((130,130*lg.height//lg.width));wm.putalpha(wm.getchannel('A').point(lambda v:int(v*.62)))
gk={k:load(pick('Karakter',s),h=470) for k,s in dict(think='889415',shock='767270',point='8fdc429c',laugh='076563').items()}
prof=Image.open(U+'1000094139.png').convert('RGB')
p1=prof.crop((0,70,720,340));p2=prof.crop((0,522,240,946)).resize((360,636))
pc=Image.new('RGBA',(720,930),'white');pc.paste(p1,(0,0));pc.paste(p2,(180,285))
cm=Image.open(U+'1000094138.png').convert('RGBA')
def card(y0,y1):
    c=cm.crop((15,y0,625,y1)).resize((660,(y1-y0)*660//610),Image.LANCZOS)
    m=Image.new('L',c.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,*c.size),26,fill=255);c.putalpha(m);return c
CM=[card(752,842),card(1212,1300),card(866,956),card(982,1070)]
FONT=R+'Font/Star Cartoon.ttf'
def ease(p):
    p=min(1,max(0,p));return 1+2.7*(p-1)**3+1.7*(p-1)**2
def put(c,im,cx,cy,s=1,rot=0,al=1):
    if s<=.02: return
    if s!=1: im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BILINEAR)
    if rot: im=im.rotate(rot,Image.BICUBIC,expand=True)
    if al<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*al)))
    c.paste(im,(int(cx-im.width/2),int(cy-im.height/2)),im)
def pop(c,im,cx,cy,t,t0,fl=True,**k):
    if t<t0: return
    put(c,im,cx,cy+(math.sin((t-t0)*4)*9 if fl else 0),s=ease((t-t0)/.28),rot=math.sin((t-t0)*3)*1.5 if fl else 0,**k)
def ring(c,im,cx,cy,t,t0,s=1):
    p=(t-t0)/.55
    if p<=0: return
    r=im
    if p<1:
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).pieslice((-80,-80,im.width+80,im.height+80),-100,-100+360*p,fill=255)
        r=im.copy();r.putalpha(ImageChops.multiply(im.getchannel('A'),m))
    put(c,r,cx,cy,s=s)
def arr(c,tx,ty,t,t0,flip=False):
    if t<t0: return
    a=ImageOps.mirror(arrow) if flip else arrow
    d=18+14*math.sin((t-t0)*9);sg=-1 if flip else 1
    put(c,a,tx-sg*(a.width/2+d),ty+a.height/2+d*.6,s=ease((t-t0)/.25))
def zoom(im,z,fx=.5,fy=.5):
    w,h=W/z,H/z;x=min(max(fx*W-w/2,0),W-w);y=min(max(fy*H-h/2,0),H-h)
    return im.resize((W,H),Image.BILINEAR,box=(x,y,x+w,y+h))
def still(sec): return fr(MAIN,sec)
def meme(k,t):
    b=fr(MF[k],t);bg=ImageOps.fit(b,(W//6,H//6)).filter(ImageFilter.GaussianBlur(4)).resize((W,H)).point(lambda v:v//2)
    bg.paste(b,(0,(H-b.height)//2));return bg.convert('RGBA')
def eqz(c,t,y=1225):
    n=28;cw=eq.width//n
    for i in range(n):
        col=eq.crop((i*cw,0,(i+1)*cw,eq.height));h=int(eq.height*(.35+.65*abs(math.sin(t*7+i*.9)*math.cos(t*3+i*.37))))+1
        col=col.resize((cw,h));tint=Image.new('RGBA',col.size,(255,215,0,255) if i%3 else (255,60,50,255));tint.putalpha(col.getchannel('A'))
        c.paste(tint,(10+i*cw,y-h),tint)

C7=pick('Video bagian cerita kocak','212506');CER=clip('c7',C7,content(C7)+','+FILL)
MF['m6']=clip('m6',pick('Video meme','233124'),content(pick('Video meme','233124'))+f',scale={W}:-2')
MEM['m6']=pick('Video meme','233124')
pcard=Image.new('RGBA',(340,330),'white');pcard.paste(prof.crop((0,75,720,340)).resize((340,125)),(0,0));pcard.paste(prof.crop((0,525,240,850)).resize((150,203)),(95,125))
pill=prof.crop((6,903,112,942)).resize((265,98)).convert('RGBA')
def bordered(im,b=5):
    im=ImageOps.expand(im.convert('RGB'),b,(255,210,0)).convert('RGBA');return im
def ccard(y0,y1):
    c=cm.crop((20,y0,625,y1)).resize((590,(y1-y0)*590//605),Image.LANCZOS)
    o=Image.new('RGBA',(c.width+16,c.height+16),(0,0,0,0));d=ImageDraw.Draw(o);d.rounded_rectangle((0,0,o.width-1,o.height-1),22,fill=(255,210,0));d.rounded_rectangle((4,4,o.width-5,o.height-5),19,fill=cm.getpixel((600,y0+6))[:3])
    o.paste(c,(8,8));return o
CM=[ccard(755,840),ccard(1215,1298),ccard(869,953),ccard(985,1068)]
def rsz(im,w,h): return im.resize((w,h),Image.LANCZOS)
yc_tall=rsz(ry,310,560);yc_wide=rsz(ry,390,215);yc=rsz(ry,300,290);red_w=rsz(rr,330,135)
def grid(t,t0):
    c=paper.copy();put(c,spk,270,560,s=ease((t-t0)/.22));return c
def base(t,z=1.05,fx=.5,fy=.5): return zoom(still(t),z,fx,fy).convert('RGBA')
def insetmeme(c,k,t,a0,b0):
    if a0<=t<b0:
        b=fr(MF[k],t-a0);b=bordered(ImageOps.fit(b,(370,290)));put(c,b,510,705,s=ease((t-a0)/.22),rot=-3)
def scene(t):
    if t<3.38:
        c=paper.copy();put(c,spk,250,500,s=ease(t/.3));pop(c,man,500,660,t,.55);pop(c,title,360,1105,t,1.0,False)
        if t>=1.5:
            d=12*math.sin(t*9);put(c,arrow,120+d,890-d,s=ease((t-1.5)/.22))
        return c
    if t<9.88:
        c=fr(K,t-3.38,False).convert('RGBA');pop(c,pcard,360,760,t,5.9,False)
        if t>=7.4: pop(c,pill,500,890,t,7.4,False);ring(c,red_w,500,890,t,7.8)
        return c
    if t<10.3: return base(t-9.88,1.05+(t-9.88)*.2)
    if t<12.5:
        c=grid(t,10.3);pop(c,load(pick('Karakter','894762'),h=400),540,1080,t,10.9)
        if t<11.8: ring(c,yc_tall,230,540,t,11.3)
        else: ring(c,yc_tall,200,530,t,11.8)
        return c
    if t<16.0:
        c=base(3.2,1.2+.04*(t-12.5),.4,.65)
        if t<14.4: ring(c,yc_wide,290,830,t,13.3)
        else: arr(c,300,850,t,14.4)
        return c
    if t<16.3: return base(7.6,1.05)
    if t<17.4: return meme('m7',t-16.3)
    if t<18.4:
        c=paper.copy();pop(c,gk['shock'],360,580,t,17.4);return c
    if t<20.6: return fr(CER,(t-18.4)*len(CER)/F/2.2,False).convert('RGBA')
    if t<42.9:
        c=base((t-20.6)*.62,1.04+.05*abs(math.sin(t*.4)))
        st=[22.4,26.3,34.4,39.4];n=sum(t>=x for x in st)-1
        if n>=0:
            sh=min(1,(t-st[n])/.3);sh=1-(1-sh)**3
            if n:
                k=CM[n-1].filter(ImageFilter.GaussianBlur(3*sh));put(c,k,360,375-145*sh,al=1-.45*sh)
                if n>1 and sh<1: put(c,CM[n-2],360,230-100*sh,al=.5*(1-sh))
            put(c,CM[n],360,375,s=.6+.4*ease((t-st[n])/.3))
        insetmeme(c,'m22',t,24.4,26.3);insetmeme(c,'m25',t,33.0,34.4);insetmeme(c,'m4',t,36.5,37.8)
        return c
    if t<45.0:
        u=t-42.9;x,y=np.load('pts.npy')[min(int(u*25),54)];z=1.2
        c=base(u,z,.55,.75);x0=min(max(.55*W-W/z/2,0),W-W/z);y0=min(max(.75*H-H/z/2,0),H-H/z)
        ring(c,ry,(x-x0)*z,(y-y0)*z,t,43.5,1.0);return c
    if t<47.4:
        c=meme('m6',t-45.0);pop(c,gk['point'],575,1100,t,45.0);return c
    return base(12,1.1)
SUB=[(float(a),float(b),x) for a,b,x in (l.split('|') for l in """0|1.4|Orang ini hampir ketabrak *speaker* cuy.
1.4|2.4|Tapi *santainya* kayak lagi
2.4|3.38|nunggu *gorengan* mateng.
3.38|4.3|Jadi ceritanya gw lagi
4.3|5.2|scroll *Instagram,*
5.2|5.9|terus nemu video di
5.9|6.8|akunnya *dedimat_id.*
6.8|7.4|Di profilnya ketulis
7.4|8.6|*31,6*
8.6|9.3|*juta* tayangan.
9.3|10.3|Gw kira salah baca.
10.3|10.9|Ada *truk* bawa speaker
10.9|11.8|numpuk setinggi *cicilan*
11.8|12.5|yang belum lunas.
12.5|13.3|Di bawahnya,
13.3|14.4|warga malah duduk *santai,*
14.4|15|ada yang *rebahan,*
15|16|kakinya *selonjoran.*
16|16.5|Ini nonton sound
16.5|17.4|apa lagi *piknik.*
17.4|18.4|Jangan *ditiru* ya cuy,
18.4|19.4|*speaker* segede lemari
19.4|19.9|kalau *nyenggol*
19.9|20.8|nggak pake permisi.
20.8|21.4|Sekarang kita intip
21.4|22.4|apa kata *netizen.*
22.4|23.4|Kata royan syawali,
23.4|24.4|itu serius ada yang *tidur.*
24.4|25|Serius bang.
25|26.3|Tidurnya level *dewa.*
26.3|27.4|Terus twenty_six komen,
27.4|28.8|maksud gua ngapain gerak sih,
28.8|29.8|diam aja di tempat.
29.8|30.8|Waduh *bahayaaa*
30.8|31.8|kalo gak gerak bisa
31.8|33|pindah alam dong!
33|33.9|*KOCAK* BET DAH
33.9|34.4|LU *MALIH!*
34.4|35|Tom claps bilang,
35|36.5|makan orang benar benar *aneh.*
36.5|37.8|Gw juga bingung bacanya,
37.8|39.4|tapi *setuju* aja dah gw mah.
39.4|40.4|Ditutup sama ghosali,
40.4|41.8|cuma komen *lol.*
41.8|42.9|Singkat, padat, *pasrah.*
42.9|43.5|Liat, udah *semepet* itu,
43.5|44|abang jaket *biru*
44|45|tetep *anteng* di tempat.
45|45.9|Menurut lu, ini *berani*
45.9|46.9|apa kelewat *santai*
46.9|47.4|nggak *cuy?*""".split('\n'))]
f1=ImageFont.truetype(FONT,50)
def subtitle(c,t):
    for a0,b0,s in SUB:
        if a0<=t<b0:
            hi=False;lines=[[]]
            for w in s.split():
                if w.startswith('*'): hi=True
                x=(w.strip('*'),hi)
                if w.endswith('*'): hi=False
                if lines[-1] and f1.getlength(' '.join(q for q,_ in lines[-1]+[x]))>500: lines.append([])
                lines[-1].append(x)
            L=Image.new('RGBA',(W,200),(0,0,0,0));d=ImageDraw.Draw(L)
            for j,l in enumerate(lines):
                x=360-f1.getlength(' '.join(q for q,_ in l))/2
                for q,h in l:
                    d.text((x,20+j*58),q,font=f1,fill=(255,215,0) if h else 'white',stroke_width=6,stroke_fill='black');x+=f1.getlength(q+' ')
            cy=215 if a0<3.3 else (1205 if 42.9<=a0<45 else 1050)
            put(c,L.crop((0,0,W,len(lines)*58+40)),360,cy,s=.65+.35*ease((t-a0)/.14))
END=47.4;TOT=49.9
small=lg.resize((108,108*lg.height//lg.width));small.putalpha(small.getchannel('A').point(lambda v:int(v*.62)))
def frame(T):
    if T>=END:
        c=scene(T).point(lambda v:v*28//100).convert('RGBA');c.putalpha(255)
        L=Image.new('RGBA',(W,H),(0,0,0,0));eqz(L,T);L.putalpha(L.getchannel('A').point(lambda v:v*35//100));c.alpha_composite(L)
        pop(c,lg.resize((400,400*lg.height//lg.width)),360,540,T,END,False);return c.convert('RGB')
    c=scene(T);subtitle(c,T)
    if 3.38<=T<3.6:
        p=(T-3.38)/.22;a=scene(3.37);n=Image.new('RGBA',(W,H));n.paste(a,(int(-W*p),0));n.paste(c,(int(W*(1-p)),0));c=n.filter(ImageFilter.BoxBlur(3))
    put(c,small,360,88)
    return c.convert('RGB')
def audio():
    S=48000;mix=np.zeros((int(TOT*S)+S,2),np.float32)
    def dec(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(S),'-f','f32le','-']),np.float32).reshape(-1,2)
    def add(p,at,g,dur=None,norm=True):
        x=dec(p) if isinstance(p,str) else p
        if norm:
            nz=np.where(np.abs(x).max(1)>.02)[0]
            if len(nz): x=x[nz[0]:]
            x=x/max(.05,np.abs(x).max())
        if dur: x=x[:int(dur*S)]
        x=x.copy();n=min(int(.12*S),len(x)//2);r=np.linspace(0,1,n)[:,None]
        x[:n]*=r;x[-n:]*=r[::-1];i=int(at*S);x=x[:len(mix)-i];mix[i:i+len(x)]+=x*g
    vo=dec(glob.glob(U+'Gen*.wav')[0]);mix[:len(vo)]+=vo*1.1
    s=lambda n:pick('Sound efek',n)
    for t in [0,.55,1.0,3.3,10.3,16.3,18.4,20.6,42.9,45.0]: add(s('whoosh-clean'),t,.33)
    add(s('whoosh-wind'),END,.35)
    for t in [.6,10.9,17.4,45.05]: add(s('mouse-click'),t,.3,.35)
    for t in [2.95,25.6,32.6]: add(s('faaah'),t,.24,1.2)
    add(s('quick-ting'),7.8,.25,.7);add(s('dry-fart'),19.8,.35);add(s('roblox'),42.3,.2,.8);add(s('hihu'),12.0,.15,.9)
    for t in [22.4,26.3,34.4,39.4]: add(s('quick-ting'),t,.18,.5)
    for p,at,d in [(K1p,3.38,6.5),(C7,18.4,2.2),(MEM['m7'],16.3,1.1),(MEM['m22'],24.4,1.8),(MEM['m25'],33.0,1.4),(MEM['m4'],36.5,1.3),(MEM['m6'],45.0,2.4)]:
        try: add(p,at,.13,d)
        except Exception as e: print('noaudio',p[-30:])
    mix=mix[:int(TOT*S)];mix=np.where(np.abs(mix)>.8,np.sign(mix)*(.8+.19*np.tanh((np.abs(mix)-.8)/.19)),mix)
    mix.astype(np.float32).tofile('a.raw')
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1:]];s=Image.new('RGB',(6*270,((len(ts)+5)//6)*480))
        for i,x in enumerate(ts): s.paste(frame(x).resize((270,480)),(i%6*270,i//6*480))
        s.save('t/p.jpg')
    else:
        audio()
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -f f32le -ar 48000 -ac 2 -i a.raw -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart /mnt/user-data/outputs/short_sound_horeg_v5.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(int(TOT*F)): p.stdin.write(frame(i/F).tobytes())
        p.stdin.close();p.wait();print('ok',TOT)

# ===== BAGIAN 2: lacak objek untuk lingkaran (jalankan sebelum render) =====
import numpy as np
from PIL import Image,ImageFilter
# v2 = modul render di atas
pts=[];last=(430,1040)
for i in range(0,int(2.2*25)):
    a=np.array(Image.open(v2.MAIN[i]).convert('RGB').resize((180,320))).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    mk=(b>90)&(b-r>45)&(b-g>20);mk[:190]=False
    ys,xs=np.nonzero(mk)
    d=np.hypot(xs*4-last[0],ys*4-last[1]);keep=d<230
    if keep.sum()>60:
        x,y=np.median(xs[keep])*4,np.percentile(ys[keep],30)*4;last=(last[0]*.5+x*.5,last[1]*.5+y*.5)
    pts.append(last)
np.save('pts.npy',np.array(pts))
# ===== BAGIAN 3: SFX tepat di frame kejadian (jalankan setelah audio dibuat) =====
import numpy as np,subprocess,glob
S=48000
def dec(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(S),'-f','f32le','-']),np.float32).reshape(-1,2).copy()
m=np.fromfile('a.raw',np.float32).reshape(-1,2).copy()
x=dec(glob.glob('r/Sound efek/uh-kaget*')[0])
a=np.abs(x).max(1);x=x[np.argmax(a>.08*a.max()):];x/=np.abs(x).max();x=x[:int(.78*S)]
x[:240]*=np.linspace(0,1,240)[:,None];n=int(.05*S);x[-n:]*=np.linspace(1,0,n)[:,None]
i=int((3.38+2.44)*S);m[i:i+len(x)]+=x*.42
np.clip(m,-.98,.98).astype(np.float32).tofile('a3.raw')
