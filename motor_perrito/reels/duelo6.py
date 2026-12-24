import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from verde import *
V=Video('duelo6','Perro contra gato: ¿quién es más listo?','batalla',97,sec=('PELEA',),sec_en=(540,284,.62)); PC,GC='#2a7bf0','#f08a2c'
def vaso(c,x,y,s=1,g=0): c.save(); c.translate(x,y); c.rotate(g); c.scale(s,s); Q=poli([(-34,-104),(34,-104),(27,0),(-27,0)]); c.drawPath(Q,rel('#dff6ff',.85)); c.drawPath(poli([(-31,-66),(31,-66),(27,0),(-27,0)]),rel('#7fd3f5',.95)); c.drawPath(Q,tra(BOR,5)); c.drawLine(-18,-90,-14,-20,tra('#ffffff',6,.8)); c.restore()
@V.toma(yo('Perro contra *gato.* ¿Quién es más *listo?*'),fondo='marca',sub=False,cola=.5,fx=[(0,'vuela3',.7),(.12,'slam',.75),('Perro+.25','dato',.8),('gato','dato',.9),('Quién','popg',.8)])
def _(d): return lambda: vs(d,'border','gato','PERRO','GATO','HACE TRUCOS','NO HACE CASO',PC,GC,eA='orgullo',eB='sospecha',tA='Perro+.25',tB='gato',tP='Quién',pregunta='¿QUIÉN ES MÁS LISTO?',dyA=96,fB=lambda c,x,Y,t: gato(d,x,Y,2.4,'sospecha',c=c,g=-.4,quien='nadie'))
@V.toma(yo('Yo me siento, doy la *pata* y ruedo. Me pagan... *una* croqueta.'),fondo='sala',entra='der',musica='jugueton',cola=.6,cam=[(0.0,(0,1.14,1290)),('Me',(-40,1.2,1290)),(1.0,(-60,1.36,1296))],fx=[(.05,'rapido',.5),('pata','ding',.7),('ruedo','resorte',.6),('una','bien',.5)])
def _(d):
    c=d.c; r=d.k((0,0),('ruedo-.25',0),('ruedo+.35',360)); d.gente('ella',220,0,1.04,[(0,'feliz'),('Me','normal')],mi=(-130,-300) if d.ya('Me') else None,mx=-.6); c.save(); c.translate(-140,36-150*math.sin(math.radians(min(180,r/2)))) if 0<r<360 else c.translate(-140,36); c.translate(0,-170) if 0<r<360 else None; c.rotate(-r); c.translate(0,170) if 0<r<360 else None; d.perro(0,0,1.0,[(0,'feliz'),('Me','ojitos'),('una','triste')],c=c,pata=d.k((0,0),('doy',0),('pata',1),('ruedo-.3',0)),cola=.9 if not d.ya('una') else .1,g=.2); c.restore()
    if d.ya('Me'): croqueta(c,84,-326,.72*max(.01,d.pop('Me')),8)
    return lambda: d.letrero('SUELDO: 1 CROQUETA',540,350,78,PC,BLA,'una-.1',-3)
@V.toma(yo('Él no hace *nada.* Le dan el *plato* entero.'),fondo='sala',entra='izq',cola=.7,cam=[(0.0,(0,1.14,1290)),(1.0,(40,1.32,1296))],fx=[(.05,'rapido',.5),('nada','grillos',.5),('plato','crunch',.8)])
def _(d):
    c=d.c; gato(d,150,-60,1.22,[(0,'dormido'),('plato','orgullo')],pose='echado',quien='nadie'); 
    if not d.ya('Le'): zetas(c,250,-300,d.t,1.1)
    z=d.pop('plato-.15'); z and plato(c,40,60,1.02*z,1); d.perro(-250,40,.86,[(0,'sospecha'),('plato','susto')],g=.4,mx=.7,quien='perro')
    return lambda: d.letrero('SUELDO: TODO',540,350,88,GC,BLA,'plato-.1',3)
@V.toma(yo('Yo rompo un *vaso...* y me *regañan.*'),fondo='cocina',entra='der',cola=.6,cam=[(0.0,(0,1.10,1240)),(1.0,(0,1.20,1240))],fx=[(.05,'rapido',.5),('vaso','vidrio',.8),('regañan','mal2',.6)])
def _(d):
    c=d.c; u=(d.t-d.w('vaso')+.06)/.5; d.gente('ella',220,0,1.04,[(0,'susto'),('regañan-.2','enojo')],mi=(-110,-430) if d.ya('regañan-.2') else None,mx=-.7,inc=-4); d.perro(-130,36,1.0,[(0,'susto'),('regañan-.2','culpa')],g=.25,mx=.5)
    if u<0: vaso(c,60,lerp(-330,30,min(1,max(0,1+u*1.0))**2),.8,40*max(0,1+u))
    esquirlas(c,60,30,u,190,16,g=200); [c.drawPath(poli([(20+k*24,60),(34+k*24,38),(44+k*24,62)]),rel('#bfeaf7',.95)) for k in range(4)] if u>=.6 else None
    return lambda: d.signo('¡NO!',330,420,'regañan-.1',190,COR,-8)
@V.toma([('perro','El gato lo tira mirándote a los *ojos...*',K_()),.45,('ella','¡Ay, perdón mi *rey!*')],fondo='cocina',entra='izq',musica='suspenso',cola=.6,cam=[(0.0,(-20,1.12,1262)),('ojos',(-60,1.46,1330)),('Ay-.1',(-60,1.52,1336)),('Ay',(20,1.10,1262)),(1.0,(20,1.15,1262))],fx=[(.05,'rapido',.4),('tira','reloj',.5),('ojos+.55','vidrio',.9),('rey','corazon',.8)])
def _(d):
    c=d.c; f=d.w('ojos')+.30; u=d.k(('tira-.3',0),(f,1),e=lambda t:t); mesa(c,-90,40,430,190); caido=(d.t-f)/.30; gato(d,-150,-176,.98,[(0,'sospecha'),('Ay','orgullo')],g=0,mx=0,my=.05,pata=1 if d.ya('tira-.3') and d.t<f+.2 else 0,quien='nadie')
    if caido<0: vaso(c,lerp(-20,122,u),-176,.86,0)
    elif caido<1: vaso(c,150,-176+216*caido**2,.86,120*caido)
    v=(d.t-f-.30)/.5; esquirlas(c,150,44,v,170,16,g=180); [c.drawPath(poli([(110+k*24,66),(124+k*24,44),(134+k*24,68)]),rel('#bfeaf7',.95)) for k in range(4)] if v>=.6 else None
    if d.ya('Ay-.15'): d.gente('ella',300,0,1.04,'pena',mi=(-150,-330),mx=-.7,inc=-9); d.corazones(-60,-560,'rey',6)
    return lambda: d.letrero('ÉL SÍ PUEDE',540,350,92,GC,BLA,'Ay',-3)
@V.toma(yo('Y eso que la ciencia dice que *yo* tengo el doble de *neuronas* en la corteza.',vel=1.12),fondo='lab',entra='der',musica='curioso',cola=.75,cam=(0,1.05,1330),fx=[(.05,'rapido',.5),('doble','cuenta',.7),('neuronas','palomita',.8)])
def _(d):
    d.perro(-205,36,.92,[(0,'normal'),('neuronas','orgullo')],cola=.8,sobre=lentes,g=.1); gato(d,215,36,1.10,[(0,'normal'),('neuronas','sospecha')],g=-.3,mx=-.6,quien='nadie')
    def r():
        c=d.c; u=d.en('doble-.2',.7)
        for X,n,v,co,t in((300,'PERRO',530,PC,'yo-.1'),(780,'GATO',250,GC,'doble-.3')):
            z=d.pop(t)
            if z: c.save(); c.translate(X,560); c.scale(z,z); M=caja(-210,-170,420,340,44); c.save(); c.translate(9,14); c.drawPath(M,rel(NOC,.3)); c.restore(); c.drawPath(M,rel(BLA)); c.drawPath(M,tra(NOC,12)); texto(c,n,0,-78,74,co); texto(c,str(int(v*u)),0,46,140,NOC); texto(c,'MILLONES DE',0,98,46,NOC); texto(c,'NEURONAS',0,150,54,co); c.restore()
        d.fuente('Jardim-Messeder y col., Front. Neuroanat., 2017',.5)
    return r
@V.toma(yo('Pero gana el *gato.* Tiene casa, comida... y un perro que *trabaja* por él.'),fondo='arena',cola=.8,musica='batalla',cam=[(0.0,(0,1.16,1330)),('Tiene',(0,1.2,1330)),(1.0,(-10,1.36,1336))],fx=[('gato','victoria',.7),('gato','confeti',.6),('trabaja','bonk',.7)])
def _(d):
    c=d.c; podio(c,120,44,320,170); gato(d,110,-136,1.16,[(0,'orgullo'),('trabaja','picaro' if False else 'orgullo')],quien='nadie',sobre=lambda q:(bigotes(q),corona(q,0,-106,.95))); trofeo(c,262,-136,.9,0,3*math.sin(d.t*4)); d.perro(-215,42,.98,[(0,'normal'),('gato','susto'),('trabaja','cansado' if False else 'triste')],g=.4,mx=.6,my=-.4); 
    if d.ya('Tiene'): plato(c,-60,74,.8,1)
    def r(): confeti(d.c,d.t-d.w('gato'),n=60) if d.ya('gato') else None; cartel(d.c,'¡GANADOR!',540,430,170,'#ffe14a',d.pop('gato')*(1-d.en('Tiene',.2)),-5); d.letrero('MI PERRO TRABAJA POR MÍ',540,420,66,GC,BLA,'trabaja-.1',-3) if d.ya('trabaja-.1') else None
    return r
@V.toma(yo('¿Tú eres equipo *perro...* o ya te *perdimos?*'),fondo='marca',cam=(0,1.22,1330),musica='jugueton',fx=[('perro','pop',.8),('perdimos','bajon',.6)],cola=.75)
def _(d):
    d.perro(-120,0,1.0,[(0,'feliz'),('perdimos','ojitos')],cola=.8,g=.1); gato(d,190,0,1.02,[(0,'sospecha'),('perdimos','orgullo')],g=-.2,quien='nadie')
    d.globo([('¿EQUIPO PERRO',98,NOC),('O EQUIPO GATO?',122,COR)],540,430,(400,790),0,rot=-3)
if __name__=='__main__': correr(V)
