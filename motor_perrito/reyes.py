"""Noche de Reyes: desierto con camellos, carta, suéter feo, correa y perrito con corona."""
from verde import *; import random as _r
def camello(c,x,y,s=1,t=0,co='#1b1140',rey=1):
    c.save(); c.translate(x,y+s*-4*abs(math.sin(t*3))); c.scale(s,s); L=lambda a,b,w: c.drawLine(*a,*b,tra(co,w)); k=10*math.sin(t*3)
    [L((X,-90),(X+l*k,-2),13) for X,l in((-50,1),(-28,-1),(30,1),(52,-1))]; c.drawPath(une(eli(0,-100,74,34),eli(-4,-136,38,30),eli(118,-186,27,13,10)),rel(co)); c.drawPath(suave([(56,-104),(92,-122),(98,-184)],False,.6),tra(co,25)); L((-70,-110),(-88,-66),7); L((106,-196),(102,-212),8)
    if rey: c.drawPath(poli([(-46,-134),(-8,-232),(34,-134)]),rel(co)); c.drawCircle(-6,-240,17,rel(co)); c.drawPath(poli([(-24,-250),(-28,-280),(-15,-264),(-6,-284),(3,-264),(16,-280),(12,-250)]),rel('#ffd84a'))
    c.restore()
def noche_reyes(c,t,cam=1,lum=1):
    """Fondo en pantalla: cielo, estrella y los tres camellos que avanzan."""
    c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=lin((0,0),(0,1920),['#0c1238','#2a2a78','#7a4a94','#e8895f'],[0,.42,.70,1]))); R=_r.Random(4)
    for k in range(80): c.drawCircle(R.uniform(0,1080),R.uniform(0,1150),R.uniform(1.6,4.6),rel('#ffffff',.3+.65*abs(math.sin(t*1.7+k))))
    estrella_reyes(c,850,330,46,t); c.drawPath(suave([(-40,1240),(200,1160),(520,1240),(820,1150),(1120,1230),(1120,2000),(-40,2000)],True,.4),rel('#4a2f6e'))
    if cam: [camello(c,-60+k*250+t*26,1208-10*k%23,.86,t+k*.7) for k in range(3)]
    c.drawPath(suave([(-40,1400),(260,1270),(640,1370),(1120,1260),(1120,2000),(-40,2000)],True,.4),rel('#36205a')); c.drawPath(suave([(-40,1600),(400,1500),(1120,1580),(1120,2000),(-40,2000)],True,.4),rel('#251545'))
def carta(c,x,y,s=1,g=0,lin_=('QUERIDOS','REYES MAGOS:'),u=1):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); M=caja(-250,-330,500,660,20); c.save(); c.translate(10,16); c.drawPath(M,rel(NOC,.3)); c.restore(); P(c,M,'#fff8e2',7); [c.drawLine(-200,Y,200,Y,tra('#9fc3e8',4,.8)) for Y in range(-150,300,62)]; texto(c,lin_[0],0,-240,64,COR); texto(c,lin_[1],0,-172,64,COR)
    n=int(5*u); R=_r.Random(3); [c.drawPath(suave([(-190+j*22,-112+k*62+R.uniform(-9,9)) for j in range(int(R.uniform(10,18)))],False),tra('#2b3a68',7)) for k in range(n)]; c.save(); c.translate(150,250); c.scale(.62,.62); [c.drawCircle(X,Y,r,rel('#2b3a68')) for X,Y,r in((0,10,40),(-50,-32,18),(-17,-56,18),(18,-56,18),(50,-32,18))]; c.restore(); c.restore()
def sueterp(c,x,y,s=1): # suéter feo sobre el perro sentado de frente
    c.save(); c.translate(x,y); c.scale(s,s); B=suave([(-60,-178),(-88,-128),(-84,-58),(-46,-44),(46,-44),(84,-58),(88,-128),(60,-178)],True,.34); P(c,B,'#1f9d57',6,(-7,-8),.8); c.save(); c.clipPath(B,skia.ClipOp.kIntersect,True)
    for Y,co in((-142,'#ffffff'),(-104,'#ff5a47'),(-68,'#ffffff')): c.drawPath(poli([(-100+k*18,Y+(9 if k%2 else -9)) for k in range(12)],False) if False else suave([(-100+k*18,Y+(9 if k%2 else -9)) for k in range(12)],False,.05),tra(co,10))
    c.restore(); P(c,cap((-50,-172),(50,-172),19,19),'#ff5a47',5); [P(c,eli(X,-108,17,17),'#ffe14a',4) for X in(-40,40)]; c.restore()
def correaf(c,a,b,f=26,co='#ff5a47'): # correa entre dos puntos con holgura f
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+f); q=suave([a,m,b],False,.7); c.drawPath(q,tra(BOR,17)); c.drawPath(q,tra(co,9))
# ---------- calle de noche y de día
from fondos import X0,X1,Y0,Y1,rect,grad,nube
def _fach(c,x,w,h,co,dia,k):
    q=co if dia else mez(co,'#1b1a48',.50); rect(c,x,-120-h,w,h,q); rect(c,x-6,-140-h,w+12,28,cla(q,.16)); rect(c,x,-190,w,70,osc(q,.78)); R=_r.Random(k)
    for a in range(2):
        for b in range(max(1,int((h-300)//250))): X=x+w*(.16+.44*a); Y=-h-70+b*230; on=R.random()<.45; rect(c,X,Y,82,110,('#bfeaf7' if dia else('#ffd67a' if on else '#20214f')),6,4); c.drawLine(X+41,Y,X+41,Y+110,tra(osc(q,.6),4)); rect(c,X-8,Y+110,98,13,cla(q,.22),3)
def calle(c,dia=0):
    if dia: grad(c,['#6fb9ea','#ffd9b0','#ffeccc'],Y0,-120,[0,.65,1]); c.drawCircle(-420,-980,230,skia.Paint(AntiAlias=True,Shader=rad((-420,-980),230,[col('#fff3c4',.9),col('#fff3c4',0)]))); c.drawCircle(-420,-980,74,rel('#fff1b8')); nube(c,420,-1300,1.4,.9); nube(c,-120,-1420,1.0,.8)
    else:
        grad(c,['#0b1036','#28246a','#4a3a86'],Y0,-120,[0,.6,1]); R=_r.Random(31)
        for _ in range(90): c.drawCircle(R.uniform(X0,X1),R.uniform(Y0,-900),R.choice((2,2.6,3.6)),rel('#ffffff',R.uniform(.4,1)))
    for k,(x,w,h,co) in enumerate(((-1100,400,820,'#e08a5a'),(-700,330,960,'#4fa3a0'),(-370,740,700,'#f0b64a'),(370,350,900,'#c96a86'),(720,400,780,'#6f9a5c'))): (k!=2) and _fach(c,x,w,h,co,dia,k)
    q='#f0b64a' if dia else mez('#f0b64a','#1b1a48',.48); rect(c,-370,-820,740,700,q); rect(c,-378,-844,756,32,cla(q,.18)); rect(c,-370,-200,740,80,osc(q,.76))
    # puerta y ventana grande
    rect(c,-300,-560,200,440,osc(q,.62),10,6); rect(c,-280,-540,160,400,'#a8502f' if dia else mez('#a8502f','#1b1a48',.4),6,4); c.drawCircle(-140,-330,9,rel('#ffd84a')); V=caja(-30,-610,340,330,12); c.drawPath(V,skia.Paint(AntiAlias=True,Shader=lin((0,-610),(0,-280),['#fff1c4','#ffcf70'] if not dia else ['#d9f3fb','#a9dcf0']))); c.drawPath(V,tra(osc(q,.5),16)); c.drawPath(V,tra(cla(q,.3),7)); rect(c,-54,-280,388,30,cla(q,.28),4,5)
    if not dia: c.drawPath(poli([(-30,-280),(310,-280),(470,120),(-190,120)]),skia.Paint(AntiAlias=True,Shader=lin((0,-280),(0,120),[col('#ffd98a',.34),col('#ffd98a',0)])))
    c.drawRect(skia.Rect.MakeLTRB(X0,-120,X1,130),rel('#cfc6bd' if dia else '#5a5488')); c.drawLine(X0,-120,X1,-120,tra('#8d857d' if dia else '#2a2549',6)); [c.drawLine(x*.9,-118,x*1.12,130,tra('#aaa198' if dia else '#474176',4)) for x in range(-1000,1100,230)]
    rect(c,X0,130,X1-X0,26,'#e9e2d8' if dia else '#7d76ad'); c.drawRect(skia.Rect.MakeLTRB(X0,156,X1,Y1),rel('#6d6f7d' if dia else '#2c2850')); [rect(c,-1000+k*330,330,190,20,'#f3e6b0' if dia else '#7a74a4',4) for k in range(7)]
    rect(c,520,-900,16,780,'#3b3f55',4,4); c.drawPath(suave([(528,-896),(528,-960),(610,-968)],False,.6),tra('#3b3f55',14)); c.drawPath(suave([(586,-966),(640,-966),(656,-930),(570,-930)],True,.2),rel('#3b3f55'))
    if not dia: c.drawPath(poli([(572,-930),(654,-930),(900,120),(330,120)]),skia.Paint(AntiAlias=True,Shader=lin((0,-930),(0,120),[col('#fff0b8',.40),col('#fff0b8',.02)]))); c.drawCircle(613,-926,60,skia.Paint(AntiAlias=True,Shader=rad((613,-926),60,[col('#fff6d0',.9),col('#fff6d0',0)])))
FO.TODOS['calle']=lambda c: calle(c,0); FO.TODOS['calle_dia']=lambda c: calle(c,1)
def en_hocico(f,y=66,s=.9): return lambda c: (c.save(),c.translate(0,y),c.scale(s,s),f(c),c.restore())
# ---------- el perro entrenador
def silbato(c): # colgado del cuello, va en f= o después del perro: (0,0)=pecho
    c.drawPath(suave([(-52,-62),(-20,-6),(0,8),(20,-6),(52,-62)],False,.5),tra(BOR,11)); c.drawPath(suave([(-52,-62),(-20,-6),(0,8),(20,-6),(52,-62)],False,.5),tra('#ffe14a',6)); P(c,une(eli(0,34,22,22),caja(-4,14,46,18,6)),'#c9d3de',5,(-5,-6)); c.drawCircle(0,34,8,rel('#2b2f45'))
def gorra(co='#f0694a'): return lambda c:(P(c,suave([(-86,-74),(-66,-128),(0,-150),(66,-128),(86,-74),(0,-92)],True,.45),co,6,(-7,-8)),P(c,suave([(-92,-78),(-40,-98),(40,-98),(92,-78),(60,-58),(0,-66),(-60,-58)],True,.4),osc(co,.82),5),c.drawCircle(0,-150,9,rel(osc(co,.7))))
def sentada(d,q,x,y,s=1.0,emo='normal',puf='#8d63d6',**k):
    """Persona sentada en un puf: medio cuerpo arriba y piernas al frente."""
    c=d.c; e=GE.ELENCO[q]; P(c,caja(x-150*s,y-150*s,300*s,150*s,46*s),puf,7,(-9,-10)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-1200,-1800,1200,y-138*s)); d.gente(q,x,y+92*s,s,emo,**k); c.restore()
    for l in(-1,1): P(c,cap((x+l*34*s,y-132*s),(x+l*40*s,y-22*s),31*s,25*s),e['pant'],5.5); P(c,suave([(x+l*40*s-28*s,y-6*s),(x+l*40*s-26*s,y-34*s),(x+l*40*s+26*s,y-34*s),(x+l*40*s+30*s,y-6*s)],True,.35),e['zap'],5)
