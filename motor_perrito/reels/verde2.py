import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verde import *
V=Video('verde2','Al chihuahua le compraron una nave','mision',73,sec=('PRODUCTO',),sec_en=(540,262,.52))
def chi(d,emo='feliz',s=1.12,**k): return lambda q: d.perro(0,160,s,emo,raza='chihuahua',c=q,quien='nadie',**k)
def espalda(c,x,y,s,f=0): # la humana vista de atrás: el pelo le tapa la cara
    c.save(); c.translate(x,y+s*(-5*abs(math.sin(f*2*math.pi)))); c.scale(s,s); q='#2b1a1d'; P(c,une(*[eli(X,-554+Y,R) for X,Y,R in((-56,-40,38),(56,-40,38),(-70,10,36),(70,10,36),(-46,54,38),(46,54,38),(0,66,44),(-30,-72,40),(30,-72,40),(0,-10,76))]),q,5.5,(-7,-8),.75,.07); [c.drawPath(suave([(X,-600),(X+12,-560),(X-6,-520)],False),tra('#4a3034',6)) for X in(-38,0,38)]; c.restore()
@V.toma(yo('Al chihuahua le compraron una *nave.*'),fondo='marca',sub=False,cola=.45,fx=[(0,'vuela3',.6),('nave','aparece',.8)])
def _(d):
    def r():
        c=d.c2; espacio(c,d.t); capsula(c,690+20*math.sin(d.t*1.4),1130+20*math.sin(d.t*2),1.26,-8+5*math.sin(d.t*1.7),chi(d,'feliz',cola=1)); recorte(d,250,1800,1.14,[(0,'sospecha'),('nave','enojo')],g=.6,mx=.7,my=-.8)
        d.globo([('AL CHIHUAHUA LE',88,NOC),('COMPRARON',88,NOC),('UNA NAVE',176,COR)],540,540,(262,1230),fijo=1,rot=-2)
    return r
@V.toma(yo('Bueno... es una *mochila.* Con ventana *panorámica,* y hoyitos para *respirar.*',vel=1.1),fondo='marca',musica='curioso',cola=.45,fx=[(0,'zap',.6),('mochila','pop',.8),('panorámica','pop2',.9),('respirar','pop2',.9)])
def _(d):
    def r():
        c=d.c2; pleno(c,'capsula',d.t/d.T,1.0,1.06,y=300); flash(c,d.t,.7)
        if d.ya('panorámica-.1'): d.letrero('VENTANA PANORÁMICA',560,262,70,COR,BLA,'panorámica-.1',-2); flecha(c,(720,330),(800,470),COR,18)
        if d.ya('respirar-.2'): d.letrero('PARA RESPIRAR',700,1330,66,TUR,BLA,'respirar-.2',2); flecha(c,(700,1270),(560,1180),TUR,18)
        recorte(d,226,1590,1.05,[(0,'normal'),('respirar','sospecha')],g=.5,mx=.6,my=-.8)
    return r
@V.toma(yo('Él va viendo el *paisaje.* Yo voy *caminando...* como un *perro.*'),fondo='parque',entra='der',musica='jugueton',cola=.75,cam=[(0.0,(20,1.16,1300)),('Yo',(0,1.2,1300)),(1.0,(-60,1.42,1300))],fx=[(.05,'rapido',.5),('paisaje','bien',.5),('caminando','pasto',.7),('perro','mal2',.6)])
def _(d):
    c=d.c; x=-24+48*d.t/d.T; f=d.t*1.15; d.gente('ella',150+x,10,1.16,'normal',fase=f); espalda(c,150+x,10,1.16,f); b=-6*abs(math.sin(f*2*math.pi)); capsula(c,150+x,-420+b,.74,1.5*math.sin(f*2*math.pi),chi(d,[(0,'feliz'),('Yo','orgullo')],cola=.8,mx=-.8 if d.ya('Yo') else .7)); d.perro(-215+x,36,.90,[(0,'sospecha'),('caminando','triste')],pose='lado',modo='camina',fase=d.t*1.5,cola=.1,mx=.6,my=-.5)
    return lambda: d.letrero('CLASE TURISTA',310,560,70,NOC,BLA,'perro-.1',-5) if d.ya('perro-.1') else (d.letrero('PRIMERA CLASE',350,520,70,COR,BLA,'paisaje-.1',-4) if d.ya('paisaje-.1') and not d.ya('Yo') else None)
@V.toma(yo('Quise subirme. No *quepo.*'),fondo='sala',entra='izq',cola=.85,cam=[(0.0,(0,1.3,1300)),(1.0,(0,1.5,1330))],fx=[(.05,'rapido',.5),('quepo','bonk',.8),('quepo+.25','zumba',.5)])
def _(d):
    c=d.c; q=d.en('quepo',.12); capsula(c,0,-190+6*math.sin(d.t*40)*q*(1-d.en('quepo+.4',.3)),1.04,3*math.sin(d.t*38)*q*(1-d.en('quepo+.4',.3)),lambda k:d.perro(6,372,1.42,[(0,'atento'),('quepo','susto')],c=k,mx=.1,sx=.96,ore=-1)); c.drawPath(suave([(150,-30),(230,-20),(300,-70),(330,-130)],False),tra(BOR,44)); c.drawPath(suave([(150,-30),(230,-20),(300,-70),(330,-130)],False),tra('#2b2f42',32)); P(c,eli(334,-140,27,33,20),'#ffffff',5)
@V.toma(yo('Es para perros *chiquitos.* Y también *gatos.*'),fondo='marca',entra='der',cola=.45,cam=(0,1.05,1390),fx=[(.05,'rapido',.5),('chiquitos','palomita',.9),('gatos','palomita',.9)])
def _(d):
    def r():
        c=d.c2; rayos(c,540,640,d.t,.3); a=d.pop('chiquitos-.15'); b=d.pop('gatos-.15')
        if a: capsula(c,300,680,.98*a,-4+2*math.sin(d.t*2),chi(d,'feliz',cola=1))
        if b: capsula(c,780,680,.98*b,4+2*math.sin(d.t*2+1),lambda q:gato(d,0,160,.92,'orgullo',c=q,quien='nadie'))
        d.letrero('SÍ CABE',300,1010,62,'#35c46a',BLA,'chiquitos-.1',-3); d.letrero('SÍ CABE',780,1010,62,'#35c46a',BLA,'gatos-.1',3); d.perro(540,1376,.60,[(0,'normal'),('gatos','triste')],c=c,my=-.6)
    return r
@V.toma(yo('Cuesta seiscientos noventa y nueve *pesos,* más envío.'),fondo='marca',sub=False,entra='der',cola=.3,cam=(0,1.05,1700),fx=[(.05,'rapido',.5),(.15,'caja',.8),(.2,'slam',.5)])
def _(d): return lambda: precio(d,'capsula','$699',(.06,.02,.94,.96),.12)
@V.toma(yo('Con este *código,* tu primera compra baja a quinientos noventa y cuatro.'),fondo='marca',sub=False,entra='der',cola=.7,cam=(0,1.05,1700),fx=[(.05,'rapido',.5),('código','zipp',.7),('baja','cuenta',.7),('baja+.55','kaching',.8)])
def _(d): return lambda: cupon(d,699,594.15,'este-.1','baja')
@V.toma(yo('Link en mi *perfil.* Y bájenlo de ahí, que ya se siente *astronauta.*'),fondo='marca',cola=.9,musica='mision',fx=[('perfil','ding',.8),('astronauta','fanfarria',.5)])
def _(d):
    def r():
        c=d.c2; espacio(c,d.t+3); capsula(c,770+30*math.sin(d.t*1.2),1010+26*math.sin(d.t*1.8),1.06,10*math.sin(d.t*1.3),chi(d,[(0,'feliz'),('astronauta','orgullo')],cola=1)); recorte(d,300,1612,1.18,[(0,'feliz'),('Y','sospecha')],g=.45,mx=.6 if d.ya('Y') else 0,my=-.7 if d.ya('Y') else 0)
        if not d.ya('Y'): d.globo([('LINK EN',92,NOC),('MI PERFIL',160,COR)],540,440,(330,1030),0,rot=-3)
        elif d.ya('astronauta-.1'): d.letrero('HOUSTON, TENGO GALLETAS',540,430,66,COR,BLA,'astronauta-.1',-3)
    return r
if __name__=='__main__': correr(V)
