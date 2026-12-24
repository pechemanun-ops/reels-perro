"""Pantalla verde: la mascota recortada (borde blanco de calcomanía) habla enfrente de la foto o la escena donde se usa el producto. También: guante, mochila cápsula, salchicha, gato, niña y utilería de Reyes."""
from combo import *
import perro as PE, random as _r
from anuncio import _im
CRO='#19c95b'
def croma(c,marcas=1):
    c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=rad((540,820),1250,['#2ae874','#19c95b','#0f9c45'],[0,.55,1])))
    for x,a in((130,.20),(410,.16),(700,.18),(965,.22)): c.drawPath(suave([(x,-40),(x+30,480),(x-22,1080),(x+18,1960)],False),skia.Paint(AntiAlias=True,Color=col('#0b7a35',a),Style=skia.Paint.kStroke_Style,StrokeWidth=34,MaskFilter=blur(14)))
    if marcas:
        for X in(120,960):
            for Y in(420,820,1220): c.drawLine(X-22,Y,X+22,Y,tra('#ffffff',8,.75)); c.drawLine(X,Y-22,X,Y+22,tra('#ffffff',8,.75))
def pleno(c,n,u=0,z0=1.0,z1=1.10,rec=None,y=150,som=.55):
    """Foto a todo lo ancho, nítida, sobre la misma foto borrosa. rec=(x0,y0,x1,y1) de 0 a 1."""
    im=_im(n); r=rec or(0,0,1,1); W,H=im.width(),im.height(); s=skia.Rect.MakeLTRB(r[0]*W,r[1]*H,r[2]*W,r[3]*H); k=max(1080/s.width(),1920/s.height()); w,h=s.width()*k,s.height()*k
    if (n,r) not in _B: S=skia.Surface(108,192); q=S.getCanvas(); q.scale(.1,.1); q.drawImageRect(im,s,skia.Rect.MakeXYWH(540-w/2,960-h/2,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); I=S.makeImageSnapshot(); S2=skia.Surface(108,192); S2.getCanvas().drawImage(I,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(4,4))); S3=skia.Surface(1080,1920); S3.getCanvas().drawImageRect(S2.makeImageSnapshot(),skia.Rect.MakeXYWH(4,4,100,184),skia.Rect.MakeWH(1080,1920),skia.SamplingOptions(skia.CubicResampler.Mitchell())); S3.getCanvas().drawRect(skia.Rect.MakeWH(1080,1920),rel('#0b1236',.30)); _B[(n,r)]=S3.makeImageSnapshot()
    c.drawImage(_B[(n,r)],0,0); h2=1080*s.height()/s.width(); z=lerp(z0,z1,u); c.save(); c.clipRect(skia.Rect.MakeXYWH(0,y,1080,h2)); c.translate(540,y+h2/2); c.scale(z,z); c.drawImageRect(im,s,skia.Rect.MakeXYWH(-540,-h2/2,1080,h2),skia.SamplingOptions(skia.CubicResampler.Mitchell())); c.restore()
    if som: c.drawRect(skia.Rect.MakeLTRB(0,1150,1080,1920),skia.Paint(Shader=lin((0,1150),(0,1560),[col('#0b1236',0),col('#0b1236',som)])))
_B={}
def recorte(d,x,y,esc,emo='normal',borde=12,raza=None,f=None,**k):
    """La mascota como calcomanía recortada: borde blanco y sombra. f(c) dibuja algo extra con ella."""
    X0=int(max(0,x-330*esc)); Y0=int(max(0,y-640*esc)); X1=int(min(1080,x+330*esc)); Y1=int(min(1920,y+70*esc)); m=borde+6; X0=max(0,X0-m); Y0=max(0,Y0-m)
    S=skia.Surface(X1-X0+m,Y1-Y0+m); q=S.getCanvas(); q.clear(0); q.translate(-X0,-Y0); so=PE.sombra; PE.sombra=lambda *a,**z:None
    try: d.perro(x,y,esc,emo,c=q,raza=raza,**k); (f and f(q))
    finally: PE.sombra=so
    im=S.makeImageSnapshot(); c=d.c2; sp=skia.SamplingOptions(skia.FilterMode.kLinear); T=lambda co,a=1: skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(col(co,a),skia.BlendMode.kSrcIn))
    c.drawImage(im,X0+12,Y0+18,sp,T(NOC,.30)); p=T('#ffffff')
    for j in range(16): a=j*math.pi/8; c.drawImage(im,X0+borde*math.cos(a),Y0+borde*math.sin(a),sp,p)
    c.drawImage(im,X0,Y0,sp)
def micro(c,x,y,s=1): # microfonito de solapa
    c.save(); c.translate(x,y); c.scale(s,s); P(c,caja(-9,6,18,34,6),'#2b2f45',4); P(c,eli(0,-8,19,22),'#4a5172',4.5); [c.drawLine(-12,Y,12,Y,tra('#2b2f45',3)) for Y in(-16,-8,0)]; c.restore()
def salchicha(c,x,y,s=1,g=0,mord=0):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); S=suave([(-118,8),(-104,-26),(-50,-30),(0,-22),(54,-30),(104,-26),(118,8),(100,34),(52,30),(0,38),(-52,30),(-102,34)],True,.5)
    if mord: S=skia.Op(S,une(*[eli(112+X,Y,30) for X,Y in((0,-26),(-14,6),(0,36),(24,4))]),skia.PathOp.kDifference_PathOp)
    P(c,S,'#c8502f',6.5,(-8,-9),.76,.08); c.save(); c.clipPath(S,skia.ClipOp.kIntersect,True); [c.drawLine(X,-20,X+20,18,tra('#8a2f18',7)) for X in(-74,-34,8,48)]; c.drawPath(suave([(-92,-12),(-40,-18),(20,-10),(80,-17)],False),tra('#f08a64',8,.75)); c.restore()
    if not mord or 1: [P(c,eli(X,4,8,7),'#e0a184',3.5) for X in((-124,) if mord else(-124,124))]
    c.restore()
def manopla(c,x,y,s=1,g=0,pelo=0,t=0):
    """Guante quita pelo azul con puntitos; (x,y)=palma."""
    c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); P(c,caja(-34,40,68,46,12),'#23263a',5); H=une(eli(0,4,44,50),*[cap((X,-20),(X*1.18,Y),15,14) for X,Y in((-31,-66),(-10,-80),(12,-80),(33,-64))],cap((-34,16),(-66,-14),15,14)); P(c,H,'#2f6bf0',5.5,(-6,-7),.8,.08); [c.drawCircle(X,Y,4.2,rel('#1b3f9c')) for X,Y in((-24,-14),(0,-16),(24,-14),(-24,10),(0,8),(24,10),(-12,28),(12,28),(-31,-46),(-10,-54),(12,-54),(32,-44),(-54,-4))]
    if pelo: [c.drawCircle(X,Y,R*min(1,pelo*1.3),rel('#f4ead9',.80)) for X,Y,R in((-18,-6,30),(16,-4,32),(0,16,30),(-4,-26,24))]; pelos(c,(-36,-40,38,32),int(16*pelo),41,.8,('#ffffff','#efe3d2','#c9ced9'))
    c.restore()
def spa(c): # turbante de toalla y pepinos en los ojos (va en sobre=)
    P(c,suave([(-92,-44),(-70,-112),(-10,-146),(58,-122),(94,-50),(40,-70),(0,-74),(-44,-68)],True,.45),'#ffffff',5.5,(-7,-8),.86); [c.drawPath(suave(q,False),tra('#c9d3de',5.5)) for q in([(-60,-76),(-20,-112),(34,-118)],[(-30,-74),(14,-100),(62,-94)])]; P(c,eli(8,-136,26,19),'#ffffff',5,(-4,-5),.86)
    for l in(-1,1): P(c,eli(l*43,-14,33,33),'#7cc24a',5); c.drawPath(eli(l*43,-14,25,25),rel('#d9f2b4')); [c.drawPath(eli(l*43+11*math.cos(a),-14+11*math.sin(a),3,5,math.degrees(a)+90),rel('#8fc65a')) for a in(0,1.26,2.51,3.77,5.03)]
DOMO=suave([(-150,150),(-172,20),(-142,-118),(-74,-188),(0,-206),(74,-188),(142,-118),(172,20),(150,150),(96,190),(-96,190)],True,.42)
def capsula(c,x,y,s=1,g=0,dentro=None,co='#2c4a86'):
    """Mochila cápsula vista por la ventana; (x,y)=centro. dentro(c)=quién va adentro (piso en y=150)."""
    c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); c.drawPath(suave([(-58,-206),(-44,-262),(44,-262),(58,-206)],False,.6),tra(BOR,31)); c.drawPath(suave([(-58,-206),(-44,-262),(44,-262),(58,-206)],False,.6),tra(co,19)); [P(c,suave([(l*150,-20),(l*196,0),(l*200,130),(l*150,160)],True,.35),osc(co,.72),6) for l in(-1,1)]
    c.save(); c.scale(1.10,1.09); P(c,DOMO,co,7,(-10,-12),.78,.08); c.restore(); c.drawPath(DOMO,rel('#111a33')); c.save(); c.clipPath(DOMO,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-220,120,220,220),rel('#c9d3de')); (dentro and dentro(c)); c.restore()
    c.save(); c.clipPath(DOMO,skia.ClipOp.kIntersect,True); c.drawPath(DOMO,rel('#bfe9ff',.13)); [c.drawPath(suave(q,True,.3),rel('#ffffff',a)) for q,a in(([(-132,-70),(-104,-122),(-84,-108),(-112,-52),(-122,40),(-142,34)],.62),([(96,-150),(130,-98),(116,-88),(82,-138)],.50))]; c.restore(); c.drawPath(DOMO,tra('#dfe8f0',15)); c.drawPath(DOMO,tra(BOR,5)); [(c.drawCircle(X,156,17,rel('#8a94a8')),c.drawCircle(X,156,10,rel('#2a3350')),c.drawCircle(X,156,17,tra(BOR,4))) for X in(-70,0,70)]; c.restore()
def espacio(c,t):
    c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=lin((0,0),(0,1920),['#0b1036','#2b1d63','#5a2f86']))); R=_r.Random(12)
    for k in range(90): a=.35+.6*abs(math.sin(t*2+k)); c.drawCircle((R.uniform(0,1200)-t*34*(1+k%3))%1200-60,R.uniform(0,1920),R.uniform(2,6),rel('#ffffff',a))
    c.drawCircle(900,420,150,rel('#ff9a5c')); c.drawCircle(872,392,150,skia.Paint(AntiAlias=True,Shader=rad((850,370),210,['#ffd08a','#ff9a5c','#d9643c']))); c.save(); c.translate(886,406); c.rotate(-18); c.drawPath(eli(0,0,262,44),tra('#ffe3ad',17,.9)); c.restore(); c.drawPath(suave([(740,360),(860,320),(1010,372)],False),tra('#d9643c',14,.5))
# --- personajes
GE.ELENCO['nina']=dict(piel='#dca27a',pelo='#3a2219',corte='chongo',ropa='#ffb52e',pant='#7a4fb8',zap='#ff6b57')
GE.ELENCO['gas']=dict(piel='#c98a5e',pelo='#241a1a',corte='corto',ropa='#ff9434',pant='#2f4a86',zap='#3a2a1c',barba=1)
RA.R['gato']=dict(nombre='GATO',tam=.80,NEG='#f0a04a',BOR='#4a2410',BCO='#fff4e0',SBC='#e6cda8',CAF='#c8742a',ROS='#ffb3a8',interior='#d98a72',oreja='parada',cara='hocico',cola='latigo',punta=1,collar='#14b8b0',craneo='manzana',cab=1.22,cuerpo=.84,ojo=1.12,cejas=1,nariz='#ff8fa0',iris=('#d8f06a','#8cc63f','#4d8a2a','#2c5a1a'))
def bigotes(c): # va en sobre= del gato: rayas y bigotes
    [c.drawPath(suave([(X,-92),(X*.86,-70),(X*.7,-54)],False),tra('#b8621e',10)) for X in(-26,0,26)]
    for l in(-1,1): [c.drawPath(suave([(l*46,30+k*9),(l*92,24+k*15),(l*134,14+k*24)],False),tra('#ffffff',9)) for k in(-1,0,1)]; [c.drawPath(suave([(l*46,30+k*9),(l*92,24+k*15),(l*134,14+k*24)],False),tra('#4a2410',4)) for k in(-1,0,1)]
def gato(d,x,y,esc=1,emo='normal',**k): d.perro(x,y,esc,emo,raza='gato',sobre=k.pop('sobre',bigotes),quien=k.pop('quien','gato'),**dict(dict(len=0),**k))
def zapato(c,x,y,s=1,g=0,co='#8a4b2a'):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); P(c,suave([(-92,-6),(-96,-74),(-58,-104),(-18,-96),(-8,-62),(48,-50),(98,-30),(104,-4)],True,.36),co,6.5,(-8,-9),.78,.08); P(c,caja(-98,-10,204,20,9),'#f3e3c2',5); c.drawPath(eli(-56,-92,37,14,8),rel(osc(co,.45))); c.drawPath(eli(-56,-92,37,14,8),tra(BOR,5)); [c.drawLine(X,Y,X+22,Y-15,tra('#f3e3c2',7)) for X,Y in((-14,-58),(6,-52),(26,-47))]; c.restore()
def regalo(c,x,y,s=1,co=COR,ci='#ffe14a'):
    c.save(); c.translate(x,y); c.scale(s,s); P(c,caja(-62,-92,124,92,10),co,6,(-8,-9)); P(c,caja(-72,-116,144,34,8),cla(co,.12),6); c.drawRect(skia.Rect.MakeLTRB(-12,-114,12,-2),rel(ci)); [P(c,suave([(0,-116),(l*44,-158),(l*62,-126)],True,.7),ci,5) for l in(-1,1)]; c.restore()
def estrella_reyes(c,x,y,r,t=0,a=1): # estrella con cola
    c.drawCircle(x,y,r*2.6,skia.Paint(AntiAlias=True,Shader=rad((x,y),r*2.6,[col('#fff3b8',.55*a),col('#fff3b8',0)]))); c.drawPath(poli([(x+r*.3,y-r*.2),(x+r*4.6,y-r*2.9),(x+r*.6,y+r*.35)]),rel('#ffe9a0',.55*a)); E=estrella(x,y,r*(1+.06*math.sin(t*4)),r*.44,5,.1*math.sin(t*2)); c.drawPath(E,rel('#ffe14a',a)); c.drawPath(E,tra('#fff9dd',5,a))
def carton(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); P(c,poli([(-230,-6),(230,-6),(262,54),(-262,54)]),'#c99a62',6); [c.drawLine(X,0,X*1.12,50,tra('#a87a45',5)) for X in(-120,0,120)]; c.restore()
def wasap(d,tel='55 1723 0036',y=560,a=0,dx=0):
    """Tarjeta verde para escribir por mensaje, con el teléfono grande (sin logotipos)."""
    c=d.c2; z=d.pop(a)
    if z<=0: return
    c.save(); c.translate(540+dx,y); c.rotate(-2+1.2*math.sin(d.t*3)); c.scale(z,z); M=caja(-450,-190,900,380,60); c.save(); c.translate(10,16); c.drawPath(M,rel(NOC,.32)); c.restore(); c.drawPath(M,rel('#1fb866')); c.drawPath(M,tra(NOC,12)); texto(c,'ESCRÍBENOS POR WHATSAPP',0,-74,66,BLA); c.drawPath(caja(-400,-30,800,160,40),rel(BLA)); c.drawPath(caja(-400,-30,800,160,40),tra(NOC,8)); texto(c,tel,0,92,118,'#0f8a48'); c.restore()
def camarita(d,x,y,r,emo='normal',a=0,borde=BLA,**k):
    """Circulito de cámara: la mascota comentando desde la esquina, con pantalla verde atrás."""
    c=d.c2; z=d.pop(a) if a else 1
    if z<=0: return
    c.save(); c.translate(x,y); c.scale(z,z); c.drawCircle(8,14,r+9,rel(NOC,.32)); O=skia.Path(); O.addCircle(0,0,r); c.save(); c.clipPath(O,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-r,-r,r,r),skia.Paint(Shader=rad((0,-r*.2),r*1.5,['#2ae874','#19c95b','#0f9c45'],[0,.55,1]))); e=r/172; so=PE.sombra; PE.sombra=lambda *a,**z:None
    try: d.perro(0,322*e,e,emo,c=c,**k)
    finally: PE.sombra=so
    c.restore(); c.drawCircle(0,0,r,tra(NOC,r*.16)); c.drawCircle(0,0,r,tra(borde,r*.09)); c.restore()
