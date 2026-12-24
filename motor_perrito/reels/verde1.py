import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verde import *; import random as _r
V=Video('verde1','Me pagaron una salchicha','jugueton',71,sec=('PRODUCTO',),sec_en=(540,262,.52))
MI=lambda q: micro(q,512,1300,1.45)
@V.toma(yo('Me pagaron una *salchicha* por decir esto.'),fondo='marca',sub=False,cola=.35,fx=[(0,'popg',.7),('salchicha','brillo',.8)])
def _(d):
    def r():
        c=d.c2; croma(c); z=1+.03*math.sin(d.t*4); recorte(d,480,1690,1.66,[(0,'normal'),('salchicha','orgullo')],f=MI,cola=.7); salchicha(c,846,1330+8*math.sin(d.t*5),1.15*z,-24)
        d.globo([('ME PAGARON UNA',92,NOC),('SALCHICHA',170,COR),('POR DECIR ESTO',80,NOC)],540,560,(500,880),fijo=1,rot=-2)
    return r
@V.toma(yo('Ese guante de atrás me quita el pelo. Todo eso... era *mío.*'),fondo='marca',musica='curioso',cola=.55,fx=[(0,'zap',.7),('guante','pop',.7),('mío','bajon',.6)])
def _(d):
    def r():
        c=d.c2; pleno(c,'guante2',d.t/d.T,1.0,1.12,y=170); flash(c,d.t,.8)
        if d.ya('Todo'): u=d.en('Todo',.45); c.drawArc(skia.Rect.MakeXYWH(120,190,760,470),-100,360*u,False,tra(NOC,30)); c.drawArc(skia.Rect.MakeXYWH(120,190,760,470),-100,360*u,False,tra('#ffe14a',17))
        recorte(d,330,1622,1.28,[(0,'feliz'),('Todo','sospecha'),('mío','triste')],f=lambda q:micro(q,354,1321,1.1),g=.45,mx=.6,my=-.8,pata=d.en('guante-.1',.25)*(1-d.en('Todo',.3)))
        if d.ya('mío-.1'): d.letrero('EVIDENCIA',770,1200,80,COR,BLA,'mío-.1',7)
    return r
@V.toma(yo('Mi humana cree que me *cepilla.* Yo creo que es mi *spa.*'),fondo='sala',entra='der',musica='tierno',cola=.7,cam=[(0.0,(10,1.26,1240)),('Yo',(0,1.30,1245)),(1.0,(-20,1.42,1252))],fx=[(.05,'rapido',.5),('cepilla','tela',.7),('spa','arpa',.7)])
def _(d):
    c=d.c; s_=d.ya('Yo-.05'); k=math.sin(d.t*6); X,Y=-66+20*k,-120+34*math.cos(d.t*6)
    d.perro(-150,30,1.02,[(0,'atento'),('Yo-.05','amor')],quien='nadie',cola=.9,sobre=spa if s_ else None,rot=3*k); d.gente('ella',182,26,1.12,[(0,'feliz'),('spa','amor')],mi=((X-182)/1.12,(Y-26)/1.12),mx=-.6,my=.3,sen=1,inc=-6); manopla(c,X-8,Y-6,.92,-52+8*k,min(1,.25+d.t/d.T),d.t)
    R=_r.Random(8); [mechon(c,X-40+(((d.t*1.1+j/9)%1))*R.uniform(-260,40),Y-30-260*((d.t*1.1+j/9)%1)*R.uniform(.5,1),1.1*(1-((d.t*1.1+j/9)%1)*.5),d.t*200+j*40,('#ffffff','#3b4059')[j%2],j) for j in range(9)]
    def r():
        camarita(d,884,300,150,[(0,'normal'),('spa','picaro')],g=-.4,mx=-.6,my=.4)
        if d.ya('spa-.05'): d.letrero('ESE SOY YO',300,420,76,TUR,BLA,'spa-.05',-4); flecha(d.c2,(300,480),(330,590),TUR,18)
    return r
@V.toma(yo('Trae puntitas suaves de *silicón,* se ajusta a tu *mano,* y sirve en seco o en el *baño.*',vel=1.12),fondo='marca',musica='jugueton',entra='der',cola=.4,cam=(0,1.05,1390),fx=[(.05,'rapido',.5),('silicón','palomita',.9),('mano','palomita',.9),('baño','palomita',.9)])
def _(d):
    def r():
        c=d.c2; rayos(c,540,620,d.t,.30); foto(c,'guante',500,620,620,1,-3+1.6*math.sin(d.t*2.2),(.44,0,1,.52)); lista(d,[('silicón','PUNTITAS SUAVES DE SILICÓN'),('mano','SE AJUSTA A TU MANO'),('baño','EN SECO O EN EL BAÑO')],1050,540,840)
        camarita(d,866,356,150,[(0,'normal'),('baño','susto')],g=-.4,mx=-.6,my=.5)
    return r
@V.toma(yo('También es para *gatos.* Ni modo.'),fondo='sala',entra='izq',cola=.65,cam=[(0.0,(0,1.36,1290)),(1.0,(-30,1.5,1292))],fx=[(.05,'rapido',.5),('gatos','aparece',.6),('Ni','mal2',.6)])
def _(d):
    gato(d,-130,30,1.18,[(0,'sospecha'),('gatos','orgullo')],g=.3); d.perro(170,34,1.0,[(0,'feliz'),('gatos',('sospecha',dict(mx=-.75))),('Ni','triste')],g=-.35)
@V.toma(yo('Cuesta doscientos cuarenta y nueve *pesos,* más envío.'),fondo='marca',sub=False,entra='der',cola=.3,cam=(0,1.05,1700),fx=[(.05,'rapido',.5),(.15,'caja',.8),(.2,'slam',.5)])
def _(d): return lambda: precio(d,'guante','$249',(.44,0,1,.52),.12)
@V.toma(yo('Con este *código,* tu primera compra baja a doscientos doce.'),fondo='marca',sub=False,entra='der',cola=.7,cam=(0,1.05,1700),fx=[(.05,'rapido',.5),('código','zipp',.7),('baja','cuenta',.7),('baja+.55','kaching',.8)])
def _(d): return lambda: cupon(d,249,211.65,'este-.1','baja')
@V.toma(yo('Link en mi *perfil.* Listo. ¿Y mi *salchicha?*'),fondo='marca',sub=False,cola=1.0,fx=[('perfil','ding',.8),('salchicha','resorte',.5),('salchicha+.55','crunch',.9)])
def _(d):
    def r():
        c=d.c2; croma(c); u=(d.t-d.w('salchicha'))/.55; m=u>=1
        recorte(d,520,1690,1.5,[(0,'feliz'),('Listo','atento'),('salchicha','ojitos'),('salchicha+.55','risa')],f=lambda q:micro(q,548,1338,1.3),my=-.7 if 0<u<1 else -.1,cola=1 if m else .4)
        if 0<=u<1: salchicha(c,lerp(1180,560,u),lerp(620,1300,u)-420*math.sin(math.pi*u),1.05,-24+500*u)
        if m: salchicha(c,520,1318,.92,6*math.sin(d.t*22),1)
        d.globo([('LINK EN',92,NOC),('MI PERFIL',160,COR)],540,480,(520,860),0,rot=-3) if not d.ya('Y') else d.globo([('¿Y MI',96,NOC),('SALCHICHA?',150,COR)],540,480,(520,860),'Y',rot=3)
    return r
if __name__=='__main__': correr(V)
