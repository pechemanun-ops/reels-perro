import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reyes import *
FB='apapacho' in os.path.basename(__file__)
V=Video('humano_apapacho' if FB else 'humano','Voy a entrenar a mi humano','jugueton',101); GO=gorra()
def coach(d,x,y,s=1.0,emo='orgullo',**k): d.perro(x,y,s,emo,sobre=k.pop('sobre',GO),**k); d.c.save(); d.c.translate(x+4*s,y-128*s); d.c.scale(s,s); silbato(d.c); d.c.restore()
@V.toma(yo('Mi propósito de Año Nuevo: entrenar a mi *humano.*'),fondo='sala',sub=False,cola=.4,cam=[(0.0,(0,1.16,1420)),(1.0,(0,1.24,1424))],fx=[(0,'silbato',.6),('humano','popg',.7)])
def _(d):
    d.gente('ella',215,-10,1.0,[(0,'normal'),('humano','susto')],mx=-.7,my=.3); coach(d,-120,40,1.16,[(0,'feliz'),('humano','orgullo')],cola=.8,g=.1)
    d.globo([('PROPÓSITO 2027:',84,NOC),('ENTRENAR A',96,NOC),('MI HUMANO',164,COR)],540,430,(430,836),fijo=1,rot=-2)
@V.toma(yo('*Siéntate.* ¡Muy *bien!* Toma tu premio.'),fondo='sala',entra='der',cola=.75,cam=[(0.0,(0,1.12,1290)),(1.0,(20,1.28,1296))],fx=[(.05,'silbato',.6),('Siéntate+.3','tela',.7),('bien','aplauso',.5),('premio','ding',.8)])
def _(d):
    c=d.c; s_=d.t>d.w('Siéntate')+.42; kw=dict(mx=-.6,my=.2)
    if s_: sentada(d,'ella',210,40,1.0,[(0,'normal'),('bien','feliz'),('premio+.2','duda')],mi=(-120,-300) if d.ya('premio') else None,**kw)
    else: P(c,caja(60,-110,300,150,46),'#8d63d6',7,(-9,-10)); d.gente('ella',210,36,1.0,'duda',**kw)
    coach(d,-185,40,1.02,[(0,'atento'),('bien','risa')],g=.3,mx=.6,pata=d.k((0,1),('Siéntate+.3',0),('premio-.1',0),('premio+.1',1)),cola=1)
    if d.ya('premio'): croqueta(c,82,-214,.8*max(.01,d.pop('premio')),8)
    return lambda: d.letrero('PREMIO: 1 CROQUETA',540,350,78,TUR,BLA,'premio-.05',-3)
@V.toma(yo('Ahora quieto... *quieto...* Ay. Otra vez el *celular.*'),fondo='sala',entra='izq',musica='curioso',cola=.75,cam=[(0.0,(0,1.12,1290)),(1.0,(-20,1.26,1296))],fx=[(.05,'rapido',.5),('Ay-.35','tel',.8),('celular','mal2',.6)])
def _(d):
    c=d.c; f=d.ya('Ay-.2'); d.gente('ella',205,0,1.04,[(0,'normal'),('Ay-.35','susto'),('Ay','feliz')],mi=(-70,-330) if f else None,md=(20,-330) if f else None,mx=-.1 if f else -.5,my=.7 if f else 0); (celular(c,178,-352,-6,1.7) if f else None); coach(d,-180,40,1.02,[(0,'atento'),('Ay','sospecha'),('celular','triste')],g=.3,mx=.6,my=-.3,pata=1 if not f else 0,cola=.2)
    return lambda: d.letrero('INTENTO 47',540,350,92,COR,BLA,'celular-.1',4)
@V.toma(yo('En la calle no *jales.* El *taco* no se va a ir.'),fondo='parque',entra='der',cola=.8,cam=[(0.0,(0,1.04,1310)),(1.0,(0,1.14,1312))],fx=[(.05,'rapido',.5),('jales','estira',.8),('taco','ding',.8)])
def _(d):
    c=d.c; x=6*math.sin(d.t*11); d.gente('ella',170+x,10,1.02,[(0,'feliz'),('taco','amor')],mi=(-160,-250),md=(170,-420),inc=13,fase=d.t*2.4,mx=.8); coach(d,-220,50,1.0,[(0,'sospecha'),('taco','picaro')],g=.3,mx=.6,cola=.1); correaf(c,(-196,-116),(12+x,-244),4)
    def r(): d.idea(lambda q: taco(q,0,16,1.8,-8),800,340,150,'jales',(716,640))
    return r
@V.toma(yo('Si lo hace bien, lo *premio.* Y si se equivoca, no le *grito.*'),fondo='sala',entra='izq',musica='tierno',cola=.55,cam=[(0.0,(0,1.06,1290)),(1.0,(0,1.16,1294))],fx=[(.05,'rapido',.5),('premio','palomita',.9),('grito','palomita',.9)])
def _(d):
    d.gente('ella',200,0,1.02,[(0,'pena'),('premio','feliz'),('grito','amor')],mx=-.6,my=.3); coach(d,-170,40,1.04,[(0,'feliz'),('grito','amor')],g=.3,mx=.5,cola=1)
    return lambda: lista(d,[('premio','SE LE PREMIA'),('grito','NO SE LE GRITA')],300,540,720)
@V.toma(yo('Va a *tardar.* Pero es de buen *corazón.*'),fondo='sala',entra='der',cola=.85,cam=[(0.0,(0,1.2,1290)),(1.0,(0,1.4,1296))],fx=[(.05,'rapido',.5),('corazón','corazon',1.0)])
def _(d):
    d.gente('ella',135,10,1.06,[(0,'normal'),('corazón','amor')],mi=(-170,-250),mx=-.8,my=.6,inc=-6); coach(d,-90,40,1.0,[(0,'sospecha'),('corazón','amor')],g=.3,mx=.6,cola=.8); d.corazones(20,-430,'corazón',8)
if FB:
    @V.toma(yo('¿Quieres entrenar al *tuyo?* Digo... a tu *perro.* Escríbele a *Apapacho.*'),fondo='parque',sub=False,cola=1.0,cam=[(0.0,(0,1.1,1420)),(1.0,(0,1.1,1420))],fx=[(.1,'popg',.7),('Digo','bonk',.6),('Apapacho','ding',.8)])
    def _(d):
        coach(d,0,40,1.05,[(0,'feliz'),('Digo','sospecha'),('Escríbele','risa')],cola=1)
        def r(): q=d.c2; wasap(d,y=470,a=.08); d.letrero('APAPACHO ENTRENADORES CANINOS',540,740,58,COR,BLA,.35,-2); z=d.pop(.6) or .001; q.save(); q.translate(540,1680); q.scale(z,z); texto(q,'San Miguel Teotongo y alrededores, CDMX',0,0,48,BLA,'baloo',bor=NOC,bw=13); q.restore()
        return r
else:
    @V.toma(yo('Etiqueta a un humano que necesite *entrenamiento.*'),fondo='marca',cola=.8,cam=(0,1.22,1330),fx=[(.05,'silbato',.5),('entrenamiento','popg',.7)])
    def _(d):
        coach(d,0,0,1.05,[(0,'feliz'),('entrenamiento','picaro')],cola=1); d.globo([('ETIQUETA A UN HUMANO',76,NOC),('QUE LO NECESITE',120,COR)],540,430,(540,750),.1,rot=-3)
if __name__=='__main__': correr(V)
