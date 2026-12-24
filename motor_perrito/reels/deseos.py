import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reyes import *
V=Video('deseos','Yo pido doce croquetas','jugueton',83)
def uvas(d,n):
    """Las doce uvas de arriba: se apagan conforme pide deseos."""
    c=d.c2
    for k in range(12):
        x=100+k*80; viva=k>=n; z=1+.35*max(0,1-d.t/.25) if k==n-1 else 1; c.save(); c.translate(x,246); c.scale(z,z)
        if viva: P(c,eli(0,0,31,33),'#7a4fd0',6,(-5,-6)); c.drawPath(eli(-10,-12,8,6),rel('#ffffff',.7)); c.drawLine(0,-33,5,-46,tra('#3c7a3a',7))
        else: c.drawCircle(0,0,31,rel('#ffd83d')); c.drawCircle(0,0,31,tra(NOC,6)); paloma(c,0,0,14,'#1f9d57')
        c.restore()
    z=max(.001,reb(min(1,d.t/.25),2.2)); c.save(); c.translate(540,366); c.scale(z,z); c.rotate(-2); M=caja(-150,-54,300,108,54); c.drawPath(M,rel(COR)); c.drawPath(M,tra(NOC,9)); texto(c,'DESEO %d'%n,0,22,64,BLA); c.restore()
FX=lambda *a: [(.0,'campana',.7),*a]
fiesta=lambda c: (P(c,poli([(-52,-92),(0,-218),(52,-92)]),'#8d63d6',6,(-6,-7)),[c.drawCircle(X,Y,9,rel(co)) for X,Y,co in((-20,-112,'#ffe14a'),(14,-128,'#ff8ad1'),(-4,-160,'#5fe0d8'),(26,-104,'#ffe14a'))],P(c,eli(0,-220,21,21),'#ffe14a',5))
@V.toma(yo('Tú comes doce *uvas.* Yo pido doce *croquetas.*'),fondo='noche',sub=False,cola=.35,cam=[(0.0,(0,1.34,1430)),(1.0,(0,1.44,1440))],fx=[(0,'popg',.7),('croquetas','crunch',.8)])
def _(d):
    c=d.c; [fuegos(c,x,y,r,((d.t+a)%1.5)/1.1,co) for a,x,y,r,co in((.2,-250,-700,190,'#ffd83d'),(.9,260,-760,210,'#ff7ad1'),(1.2,0,-860,170,'#5fe0d8')) if ((d.t+a)%1.5)<1.1]; d.perro(-40,0,1.06,[(0,'feliz'),('croquetas','amor')],cola=1,sobre=fiesta); plato(c,190,20,.82,1)
    d.globo([('TÚ COMES 12 UVAS.',84,NOC),('YO PIDO',96,NOC),('12 CROQUETAS',138,COR)],540,470,(500,800),fijo=1,rot=-2)
@V.toma(yo('Uno. Que no te *vayas.*'),fondo='puerta',cola=.2,entra='der',cam=[(0.0,(0,1.08,1290)),(1.0,(0,1.14,1290))],fx=FX())
def _(d): d.gente('ella',150,-10,1.02,'pena',fase=None,mx=-.6); maleta(d.c,290,6,.9); d.perro(-150,34,.95,[(0,'ojitos'),('vayas','triste')],g=.35,mx=.6); return lambda: uvas(d,1)
@V.toma(yo('Dos. Si te vas, que *regreses.*'),fondo='abierta',cola=.2,entra='izq',cam=[(0.0,(0,1.08,1290)),(1.0,(0,1.14,1290))],fx=FX(('regreses','arpa',.5)))
def _(d): d.gente('ella',110,-10,1.02,'amor',mi=(-150,-430),md=(150,-430),mx=-.6); d.perro(-140,34-46*abs(math.sin(d.t*7))*(1 if d.ya('regreses-.2') else 0),.95,[(0,'triste'),('regreses-.2','risa')],g=.3,cola=1); d.corazones(-20,-420,'regreses',6); return lambda: uvas(d,2)
@V.toma(yo('Tres. Que regreses con *pollo.*'),fondo='abierta',cola=.2,entra='der',cam=[(0.0,(10,1.12,1290)),(1.0,(10,1.18,1290))],fx=FX(('pollo','ding',.8)))
def _(d): d.gente('ella',140,-10,1.02,'feliz',mi=(-150,-330),mx=-.6); pollito(d.c,-34,-352,1.5); d.perro(-170,34,.95,[(0,'atento'),('pollo','amor')],g=.35,mx=.7,my=-.8,cola=1); return lambda: uvas(d,3)
@V.toma(yo('Cuatro. Que se te *caiga* el pollo.'),fondo='cocina',cola=.35,entra='izq',cam=[(0.0,(0,1.12,1290)),(1.0,(0,1.18,1290))],fx=FX(('caiga','resorte',.5),('caiga+.35','crunch',.8)))
def _(d):
    u=d.en('caiga',.35,lambda t:t); d.gente('ella',170,-10,1.02,[(0,'feliz'),('caiga','susto')],mi=(-150,-330),mx=-.6); m=u>=1
    if not m: pollito(d.c,lerp(-4,-120,u),lerp(-352,-170,u),1.5)
    d.perro(-150,34,1.0,[(0,'picaro'),('caiga','atento'),('caiga+.35','risa')],g=.2,my=-.7 if not m else 0,cola=1)
    if m: pollito(d.c,-140,-176+6*math.sin(d.t*26),1.0)
    return lambda: uvas(d,4)
@V.toma(yo('Cinco. Más *paseos.*'),fondo='parque',cola=.2,entra='der',cam=(0,1.24,1300),fx=FX(('paseos','pasto',.7)))
def _(d): x=-150+190*d.t/d.T; pasto(d.c); d.perro(x,30,1.05,'risa',pose='lado',modo='corre',fase=d.t*3.2,cola=1); polvo(d.c,x-120,30,d.t,7,110); return lambda: uvas(d,5)
@V.toma(yo('Seis. Menos *baños.*'),fondo='bano',cola=.35,entra='izq',cam=[(0.0,(0,1.3,1300)),(1.0,(0,1.42,1300))],fx=FX(('baños','splash',.6)))
def _(d): d.perro(0,10,1.05,'triste',cola=0,ore=-1); c=d.c; P(c,suave([(-240,-120),(240,-120),(210,40),(-210,40)],True,.2),'#ffffff',7,(-8,-9)); [c.drawCircle(-200+k*50,-128+9*math.sin(d.t*3+k),34+6*(k%3),rel('#ffffff')) for k in range(9)]; [c.drawCircle(-200+k*50,-128+9*math.sin(d.t*3+k),34+6*(k%3),tra('#a9d8e8',4)) for k in range(9)]; P(c,eli(0,-392+4*math.sin(d.t*4),60,34),'#ffffff',5); return lambda: uvas(d,6)
@V.toma(yo('Siete. Que el del gas me pida *perdón.*'),fondo='puerta',cola=.35,entra='der',cam=[(0.0,(0,1.14,1290)),(1.0,(0,1.24,1290))],fx=FX(('perdón','bajon',.5)))
def _(d):
    c=d.c; d.gente('gas',170,-6,1.02,[(0,'susto'),('perdón-.1','pena')],mi=(-22,-352),md=(22,-352),mx=-.6,inc=-7 if d.ya('perdón-.1') else 0); gorrito(c,166 if not d.ya('perdón-.1') else 100,-596 if not d.ya('perdón-.1') else -588,1.0); P(c,caja(270,-170,96,176,30),'#7f93aa',6,(-7,-8)); P(c,caja(296,-206,44,40,10),'#5b6d84',5); texto(c,'GAS',318,-66,44,BLA); d.perro(-150,34,1.0,[(0,'enojo'),('perdón','orgullo')],g=.35,mx=.6); return lambda: uvas(d,7)
def camota(d,n,g):
    c=d.c; cama(c,0,0,1.15,'#ff7a68'); 
    if n==8: c.save(); c.clipRect(skia.Rect.MakeLTRB(-900,-1500,900,-70)); d.gente('ella',-190,120,.86,'feliz',mx=.6); c.restore(); cobija(c,0,0,1.15,'#ff7a68',d.g); d.perro(110,-150,.80,'ojitos',g=-.3,mx=-.6,quien='perro')
    else: d.perro(-10,-150,1.02,'orgullo',pose='echado',quien='perro'); d.gente('ella',330,60,.80,'cansado',mx=-.6)
@V.toma(yo('Ocho. Que tu cama sea *nuestra.*'),fondo='cuarto',cola=.2,entra='izq',cam=[(0.0,(0,1.08,1300)),(1.0,(0,1.14,1300))],fx=FX())
def _(d): camota(d,8,0); return lambda: uvas(d,8)
@V.toma(yo('Nueve. Olvídalo. Ya es *mía.*'),fondo='cuarto',cola=.4,entra='der',cam=[(0.0,(40,1.08,1300)),(1.0,(40,1.16,1300))],fx=FX(('mía','bien',.5)))
def _(d): camota(d,9,0); return lambda: uvas(d,9)
@V.toma(yo('Diez. Menos *cohetes.*'),fondo='noche',cola=.35,entra='izq',musica='tierno',cam=[(0.0,(0,1.08,1300)),(1.0,(0,1.16,1300))],fx=FX(('cohetes','truena',.7)))
def _(d): fuegos(d.c,-220,-640,240,max(0,d.t-d.w('cohetes'))/1.1,'#ffd83d') if d.ya('cohetes') else None; d.gente('ella',120,0,1.02,[(0,'pena'),('cohetes','amor')],mi=(-150,-250),mx=-.6,my=.4,inc=-6); d.perro(-90+2.5*math.sin(d.t*45),30,.92,'susto',ore=-1,g=.3); return lambda: uvas(d,10)
@V.toma(yo('Once. Una casa, para los que duermen en la *calle.*'),fondo='noche',cola=.55,entra='der',cam=[(0.0,(0,1.3,1300)),(1.0,(-10,1.62,1310))],fx=FX(('calle','corazon',.8)))
def _(d): carton(d.c,0,40,1.05); d.perro(0,56,.98,[(0,'triste'),('casa','ojitos'),('calle',('triste',dict(agua=1)))],raza='solovino',cola=.1,quien='nadie'); nevada(d.c2,d.t,20,.35); return lambda: uvas(d,11)
@V.toma(yo('Y doce. Otro año... *contigo.*'),fondo='sala',cola=.9,entra='izq',cam=[(0.0,(0,1.08,1290)),(1.0,(0,1.18,1296))],fx=FX(('contigo','arpa',.7)))
def _(d): d.gente('ella',130,10,1.06,[(0,'feliz'),('contigo','amor')],mi=(-170,-250),mx=-.8,my=.6,inc=-6); d.perro(-90,40,1.0,[(0,'ojitos'),('contigo','amor')],g=.3,mx=.6,cola=.8); d.corazones(20,-430,'contigo',8); return lambda: uvas(d,12)
@V.toma(yo('Y no me des *uvas:* son *tóxicas* para mí. ¿Qué pediría el *tuyo?*'),fondo='noche',cola=.9,cam=(0,1.25,1330),fx=[(.05,'mal2',.5),('tóxicas','golpazo',.6),('tuyo','ding',.8)])
def _(d):
    d.perro(0,0,1.0,[(0,'atento'),('tóxicas','sospecha'),('Qué','feliz')],cola=.8,sobre=fiesta)
    def r():
        if not d.ya('Qué'):
            c=d.c2; z=d.pop('uvas-.2')
            if z: c.save(); c.translate(540,470); c.scale(z*1.7,z*1.7); [P(c,eli(X,Y,29,31),'#7a4fd0',5) for X,Y in((-54,-30),(0,-34),(54,-30),(-28,16),(28,16),(0,60))]; c.drawLine(0,-62,8,-100,tra('#3c7a3a',10)); c.restore()
            if d.ya('tóxicas'): equis(c,540,480,150*min(1,d.pop('tóxicas')))
            d.fuente('ASPCA, control de envenenamiento animal','tóxicas')
        else: d.globo([('¿QUÉ PEDIRÍA',96,NOC),('EL TUYO?',160,COR)],540,460,(540,800),'Qué',rot=-3)
    return r
if __name__=='__main__': correr(V)
