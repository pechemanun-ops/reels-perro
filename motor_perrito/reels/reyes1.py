import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reyes import *
V=Video('reyes1','Queridos Reyes Magos','tierno',61)
COR_=lambda c: corona(c,0,-108,1.05)
@V.toma(yo('Queridos Reyes *Magos:* este año me porté... más o *menos.*'),fondo='marca',sub=False,cola=.45,fx=[(0,'arpa',.7),('menos','bonk',.7)])
def _(d):
    def r():
        c=d.c2; noche_reyes(c,d.t+1.5); recorte(d,540,1700,1.5,[(0,'ojitos'),('más','sospecha'),('menos','culpa')],sobre=COR_,cola=.6)
        d.globo([('QUERIDOS REYES MAGOS:',72,NOC),('ME PORTÉ...',96,NOC),('MÁS O MENOS',138,COR)],540,470,(540,846),fijo=1,rot=-2)
    return r
@V.toma(yo('Sí me comí la *chancla.* Pero estaba *sola.*'),fondo='sala',entra='der',musica='jugueton',cola=.7,cam=[(0.0,(0,1.24,1250)),('Pero',(-90,1.4,1300)),(1.0,(-110,1.5,1310))],fx=[(.05,'rapido',.5),('chancla','crunch',.8),('sola','bien',.5)])
def _(d):
    d.gente('ella',210,0,1.08,[(0,'enojo'),('sola','cansado')],mi=(-40,-470) if not d.ya('Pero') else None,mx=-.8,inc=-3); d.perro(-150,36,1.0,[(0,'culpa'),('Pero','picaro')],g=.3,mx=.5); chancla(d.c,24,6,.95,64)
@V.toma(yo('Y no, no quiero otro *suéter.*'),fondo='sala',entra='izq',cola=.75,cam=[(0.0,(0,1.32,1290)),(1.0,(0,1.5,1300))],fx=[(.05,'rapido',.5),('suéter','mal2',.7)])
def _(d):
    d.perro(0,34,1.1,[(0,'enojo'),('suéter','triste')],cola=0); sueterp(d.c,0,34,1.1)
    return lambda: d.letrero('NAVIDAD PASADA',540,420,78,TUR,BLA,.25,-4)
@V.toma(yo('Quiero mi *cajita.* Con orejas de *res,* patitas de *pollo,* y un *juguete.*',vel=1.1),fondo='marca',musica='mision',cola=.5,fx=[(0,'arpa',.7),('res','palomita',.9),('pollo','palomita',.9),('juguete','palomita',.9)])
def _(d):
    def r():
        c=d.c2; pleno(c,'caja_biby',d.t/d.T,1.0,1.06,y=170); flash(c,d.t,.7); lista(d,[('res','OREJAS DE RES'),('pollo','PATITAS DE POLLO'),('juguete','Y UN JUGUETE')],1050,560,700)
        camarita(d,158,838,130,[(0,'ojitos'),('juguete','risa')],g=.4,mx=.6,my=-.6)
    return r
@V.toma(yo('Todo natural, deshidratado, y sin *conservadores.*'),fondo='marca',entra='der',cola=.4,fx=[(.05,'rapido',.5),('conservadores','palomita',.9)])
def _(d):
    def r():
        c=d.c2; pleno(c,'caja_nicky',d.t/d.T,1.0,1.07,y=60)
        d.letrero('SIN CONSERVADORES',540,1310,82,'#1f9d57',BLA,'sin-.1',-2)
    return r
@V.toma(yo('La chica cuesta cien *pesos.* La grande, *doscientos.*'),fondo='marca',sub=False,entra='der',musica='jugueton',cola=.5,fx=[(.05,'rapido',.5),('cien','caja',.8),('doscientos','caja',.8)])
def _(d):
    def r():
        c=d.c2; rayos(c,540,760,d.t,.3); foto(c,'caja',540,470,700,1,-2+1.2*math.sin(d.t*2),(.10,.08,.93,.90))
        for w,t,p,X,co in(('La','CHICA','$100',300,TUR),('doscientos-.45','GRANDE','$200',780,COR)):
            z=d.pop(w if w!='La' else .1)
            if z: c.save(); c.translate(X,1000); c.scale(z,z); M=caja(-215,-170,430,340,48); c.save(); c.translate(9,14); c.drawPath(M,rel(NOC,.3)); c.restore(); c.drawPath(M,rel(BLA)); c.drawPath(M,tra(NOC,12)); c.drawPath(caja(-190,-146,380,96,30),rel(co)); texto(c,t,0,-74,72,BLA); texto(c,p,0,104,146,NOC); c.restore()
        recorte(d,540,1800,.98,[(0,'feliz'),('doscientos','risa')],sobre=COR_,cola=1)
    return r
@V.toma(yo('Pídela por WhatsApp antes del seis de *enero.* Prometo ya no comer... *chanclas.*'),fondo='marca',sub=False,cola=1.0,musica='tierno',fx=[(.1,'popg',.7),('enero','campana',.6),('chanclas','resorte',.6)])
def _(d):
    def r():
        c=d.c2; noche_reyes(c,d.t+4); wasap(d,y=470,a=.08); d.letrero('ANTES DEL 6 DE ENERO',540,760,74,COR,BLA,'antes-.1',-2); m=d.ya('chanclas-.1')
        recorte(d,540,1700,1.36,[(0,'feliz'),('Prometo','ojitos'),('chanclas-.1','picaro')],sobre=COR_,cola=.8,lleva=None,f=(lambda q: chancla(q,548,1392,.95,78,mord=1)) if m else None)
        z=d.pop(.5); c.save(); c.translate(540,1790); c.scale(z or .001,z or .001); texto(c,'San Miguel Teotongo y CDMX',0,0,54,BLA,'baloo',bor=NOC,bw=14); c.restore()
    return r
if __name__=='__main__': correr(V)
