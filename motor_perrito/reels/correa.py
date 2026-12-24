import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reyes import *
V=Video('correa','Yo no jalo, tú caminas lento','jugueton',67)
@V.toma(yo('Yo no *jalo* la correa. Tú caminas muy *lento.*'),fondo='parque',sub=False,cola=.45,cam=[(0.0,(0,1.04,1390)),(1.0,(0,1.10,1396))],fx=[(0,'popg',.7),('jalo','estira',.7),('lento','bonk',.6)])
def _(d):
    c=d.c; x=6*math.sin(d.t*9); d.gente('ella',230,24,1.02,[(0,'susto'),('lento','cansado')],mi=(-150,-330),md=(-130,-300),inc=-16,fase=d.t*2.6); d.perro(-170+x,60,1.16,[(0,'orgullo'),('lento','picaro')],pose='lado',modo='camina',mira=-1,fase=d.t*2.4,cola=1); correaf(c,(-252+x,-176),(80,-318),-10); polvo(c,-20+x,66,d.t,7,90)
    d.globo([('YO NO JALO.',104,NOC),('TÚ CAMINAS',100,NOC),('MUY LENTO',150,COR)],540,430,(300,930),fijo=1,rot=-2)
@V.toma(yo('Bueno... sí *jalo.* Es que allá hay un *árbol,* un *perro,* y un *taco.*'),fondo='parque',entra='der',musica='curioso',cola=.6,cam=[(0.0,(0,1.3,1320)),(1.0,(0,1.42,1330))],fx=[(.05,'rapido',.5),('árbol','pop',.8),('perro','pop',.8),('taco','ding',.9)])
def _(d):
    c=d.c; d.perro(0,40,1.05,[(0,'culpa'),('Es','atento'),('taco','amor')],g=d.k((0,0),('árbol',-.6),('perro',.6),('taco',0)),mx=d.k((0,0),('árbol',-.8),('perro',.8),('taco',0)),my=-.7,cola=d.k((0,.1),('árbol',.6),('taco',1)))
    def r():
        for w,X,Y,f in(('árbol',220,560,lambda q:FO.arbol(q,0,70,.42)),('perro',860,560,lambda q:d.perro(0,86,.44,'feliz',raza='golden',c=q,quien='nadie')),('taco',540,420,lambda q:taco(q,0,14,1.9,-8))):
            z=d.pop(w+'-.08')
            if z: q=d.c2; q.save(); q.translate(X,Y); q.scale(z,z); q.drawCircle(8,13,146,rel(NOC,.28)); q.drawCircle(0,0,146,rel(BLA)); q.drawCircle(0,0,146,tra(NOC,12)); O=skia.Path(); O.addCircle(0,0,138); q.save(); q.clipPath(O,skia.ClipOp.kIntersect,True); f(q); q.restore(); q.restore()
    return r
@V.toma(yo('Nadie me ha *explicado* qué esperas de mí. Solo me dices *no.*'),fondo='parque',entra='izq',musica='tierno',cola=.7,cam=[(0.0,(0,1.2,1290)),(1.0,(-40,1.36,1300))],fx=[(.05,'rapido',.5),('Solo','mal2',.5),('no','golpazo',.6)])
def _(d):
    d.gente('ella',190,10,1.06,[(0,'duda'),('Solo','enojo')],mi=(-120,-430) if d.ya('Solo') else None,mx=-.7,inc=-4); d.perro(-150,44,1.0,[(0,'ojitos'),('Solo','triste')],g=.35,mx=.6)
    def r():
        for k,(X,Y,s,a) in enumerate(((760,330,110,'Solo'),(300,420,130,'me+.12'),(560,560,190,'no-.05'))):
            if d.ya(a) and d.ya('Solo'): d.signo('NO',X,Y,a,s,COR,(-8,7,-3)[k])
    return r
@V.toma(yo('En *Apapacho* me enseñan sin *gritos* ni *jalones.* Y también enseñan a mi *humana.*',vel=1.1),fondo='parque',entra='der',musica='mision',cola=.5,cam=[(0.0,(0,1.0,1290)),(1.0,(0,1.06,1296))],fx=[(.05,'rapido',.5),('gritos','palomita',.9),('jalones','palomita',.9),('humana','palomita',.9)])
def _(d):
    d.gente('el',-250,0,1.0,'feliz',md=(130,-300),mx=.6,inc=4,sen=1); d.perro(-10,44,.92,[(0,'atento'),('humana','risa')],g=-.3,mx=-.6,my=-.3,pata=d.k((0,0),('gritos',0),('gritos+.2',.8),('jalones',.8),('Y',0)),cola=1); d.gente('ella',250,0,1.0,[(0,'normal'),('humana','feliz')],mi=(-140,-250),mx=-.6)
    return lambda: lista(d,[('gritos','SIN GRITOS'),('jalones','SIN JALONES'),('humana','TAMBIÉN APRENDES TÚ')],240,540,760)
@V.toma(yo('Y solo atienden a *tres* perros al día, para darme *tiempo.*'),fondo='parque',entra='izq',cola=.5,cam=[(0.0,(0,1.12,1300)),(1.0,(0,1.24,1310))],fx=[(.05,'rapido',.5),('tres','pop',.8),('tiempo','bien',.5)])
def _(d):
    for k,(X,rz,w) in enumerate(((-270,'solovino',.0),(270,'golden',.0),(0,None,.0))): d.perro(X,34+(24 if k==2 else 0),.92 if k==2 else .84,[(0,'feliz'),('tiempo','risa')],raza=rz,cola=1,quien='perro' if k==2 else 'nadie')
    return lambda: d.letrero('SOLO 3 AL DÍA',540,430,104,COR,BLA,'solo-.05',-3)
@V.toma(yo('Mándales *mensaje.* Yo te espero aquí... *jalando* tantito.'),fondo='parque',sub=False,cola=1.0,cam=[(0.0,(0,1.1,1420)),(1.0,(0,1.1,1420))],fx=[(.1,'popg',.7),('jalando','estira',.7)])
def _(d):
    c=d.c; b=d.ya('jalando-.05'); x=10*math.sin(d.t*24) if b else 0; d.perro(-40+x,40,1.05,[(0,'feliz'),('jalando-.05','picaro')],pose='lado' if b else 'frente',modo='camina' if b else 'parado',mira=-1 if b else 1,fase=d.t*2.6,cola=1)
    if b: correaf(c,(-116+x,-176),(620,-300),-10); polvo(c,60+x,40,d.t,7,90)
    def r():
        q=d.c2; wasap(d,y=470,a=.08); d.letrero('APAPACHO ENTRENADORES CANINOS',540,740,58,COR,BLA,.35,-2); z=d.pop(.6) or .001; q.save(); q.translate(540,1680); q.scale(z,z); texto(q,'San Miguel Teotongo y alrededores, CDMX',0,0,48,BLA,'baloo',bor=NOC,bw=13); q.restore()
    return r
if __name__=='__main__': correr(V)
