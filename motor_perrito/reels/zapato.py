import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reyes import *
V=Video('zapato','El perro que se robaba un zapato','triste',89); SO_='solovino'; ZA='#d9534a'
nar=lambda t,vel=1.09: [('narra',t,dict(vel=vel))]
@V.toma(nar('Este perro se robaba un *zapato* cada *noche.*'),fondo='calle',sub=False,cola=.35,cam=[(0.0,(-30,1.22,1330)),(1.0,(50,1.34,1334))],fx=[(.0,'grillos',.4),('zapato','pop',.7)])
def _(d):
    c=d.c; x=-190+150*d.t/d.T; d.perro(x,30,1.16,[(0,'sospecha'),('noche','picaro')],raza=SO_,pose='lado',modo='camina',fase=d.t*2.0,quien='nadie',cola=.4); zapato(c,x+176,-196+5*math.sin(d.t*12),.86,8,ZA)
    return lambda: (cartel(d.c2,'SE ROBABA UN ZAPATO',540,400,120,'#ffe14a',1,-3,900),cartel(d.c2,'CADA NOCHE',540,560,150,'#ff6a55',1,-3,760))
@V.toma(nar('Nunca los *mordía.* Los ponía junto a él... y *esperaba.*'),fondo='calle',entra='der',cola=.45,cam=[(0.0,(-20,1.30,1262)),(1.0,(-10,1.50,1262))],fx=[(.05,'rapido',.4),('esperaba','grillos',.5)])
def _(d):
    c=d.c; carton(c,-60,66,1.12); d.perro(-120,60,1.0,[(0,'normal'),('esperaba-.2','ojitos')],raza=SO_,quien='nadie',cola=.3,my=-.9 if d.ya('esperaba-.2') else 0,g=.2); zapato(c,120,74,.86,-4,ZA)
@V.toma(nar('Porque una noche vio, por una *ventana,* que los niños dejan un zapato... y amanece un *regalo.*'),fondo='calle',entra='izq',musica='tierno',cola=.5,cam=[(0.0,(30,1.16,1270)),(1.0,(50,1.34,1270))],fx=[(.05,'rapido',.4),('zapato','pop',.7),('regalo','arpa',.8),('regalo+.05','aparece',.6)])
def _(d):
    c=d.c; c.save(); c.clipPath(caja(-26,-606,332,322,10),skia.ClipOp.kIntersect,True); d.gente('nina',64,-180,.60,[(0,'feliz'),('regalo','risa')],mi=(-90,-430) if d.ya('regalo') else None,md=(100,-300) if not d.ya('regalo') else (90,-430),quien='nadie') if False else d.gente('nina',56,-150,.62,[(0,'feliz'),('regalo','risa')],mi=(-100,-520) if d.ya('regalo') else None,md=(100,-520) if d.ya('regalo') else (120,-250)); z=d.pop('zapato'); 
    if z: zapato(c,214,-300,.62*z,0,'#4f8fe0')
    c.restore(); u=d.pop('regalo')
    if u: regalo(c,226,-322,.72*u)
    c.drawPath(caja(-54,-280,388,30,4),rel('#a08a60'));
    d.perro(-190,44,.98,[(0,'atento'),('regalo','amor')],raza=SO_,pose='lado',quien='nadie',cola=d.k((0,.1),('regalo',.1),('regalo+.2',.9)),my=-.8,g=.2)
@V.toma(nar('Así que la noche del cinco de *enero,* él también dejó el *suyo.*'),fondo='calle',entra='der',cola=.6,cam=[(0.0,(-10,1.26,1262)),(1.0,(-10,1.40,1262))],fx=[(.05,'rapido',.4),('enero','campana',.6),('suyo','pop',.7)])
def _(d):
    c=d.c; carton(c,-60,66,1.12); a=d.ya('suyo'); d.perro(-130,60,1.0,[(0,'ojitos'),('suyo','feliz')],raza=SO_,quien='nadie',cola=.5,my=-.7,g=.25); zapato(c,130,74-(0 if a else 30),.86,-4,ZA)
    return lambda: estrella_reyes(d.c2,lerp(820,760,d.t/d.T),330,44,d.t,min(1,d.t/.5))
@V.toma(nar('Se quedó *despierto* todo lo que *pudo.*',1.04),fondo='marca',cola=.8,sub=True,fx=[(0,'arpa',.5)])
def _(d):
    def r():
        c=d.c2; noche_reyes(c,d.t*1.6+1.2); c.save(); c.translate(0,0); carton(c,560,1330,1.05); d.perro(500,1326,.86,[(0,'ojitos'),('todo',('normal',dict(abre=.6))),('pudo-.1','dormido')],c=c,raza=SO_,pose='echado',quien='nadie',cola=0); zapato(c,810,1330,.78,-4,ZA); zetas(c,640,1080,d.t,1.1) if d.ya('pudo+.2') else None; c.restore()
    return r
@V.toma(nar('Pero en la mañana, el zapato estaba *vacío.*'),fondo='calle_dia',entra='der',musica='triste',cola=.8,cam=[(0.0,(-10,1.30,1262)),(1.0,(10,1.58,1262))],fx=[(.05,'rapido',.4),('vacío','bajon',.6)])
def _(d):
    c=d.c; carton(c,-60,66,1.12); d.perro(-130,60,1.0,[(0,'atento'),('vacío-.2',('triste',dict(agua=1)))],raza=SO_,quien='nadie',cola=0,g=.45,mx=.7,my=.6,i=.2 if d.ya('vacío-.2') else 0); zapato(c,130,74,.86,-4,ZA)
@V.toma(nar('Entonces llegó una *niña.* El zapato era *suyo.*'),fondo='calle_dia',entra='izq',cola=.45,cam=[(0.0,(20,1.14,1268)),(1.0,(20,1.26,1268))],fx=[(.05,'rapido',.4),('niña','pasto',.4),('suyo','bonk',.5)])
def _(d):
    c=d.c; u=d.k((0,0),(.05,0),('niña+.1',1)); x=lerp(620,240,u); d.gente('nina',x,30,.86,[(0,'normal'),('suyo','susto')],mx=-.7,my=.4,fase=d.t*1.6 if u<1 else None,mi=(-110,-350) if d.ya('suyo') else None); P(c,eli(x-33,22,37,17),'#ffffff',5); carton(c,-90,66,1.0); d.perro(-170,60,.98,[(0,'triste'),('niña','susto'),('suyo','culpa')],raza=SO_,quien='nadie',cola=0,g=.35,mx=.7,ore=-.8); zapato(c,44,74,.80,-4,ZA)
@V.toma(nar('Ella no se *enojó.* Le metió algo *adentro.*'),fondo='marca',cola=.35,musica='tierno',fx=[('adentro','ding',.9)])
def _(d):
    def r():
        c=d.c2; c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=rad((540,800),1200,['#ffe9bd','#ffcf7a','#f2a64c'],[0,.5,1]))); rayos(c,540,860,d.t,.25); zapato(c,540,1120,3.6,-3,ZA); u=d.en('adentro-.3',.5)
        if u: c.save(); c.translate(lerp(620,300,u),lerp(250,640,u)); c.rotate(10*math.sin(d.t*5)); placa(c,0,0,1.9,''); c.restore()
    return r
@V.toma(nar('Una *placa,* con la dirección de su *casa.*'),fondo='marca',cola=.6,fx=[('placa','brillo',.8),('casa','corazon',1.0)])
def _(d):
    def r():
        c=d.c2; c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=rad((540,800),1200,['#ffe9bd','#ffcf7a','#f2a64c'],[0,.5,1]))); rayos(c,540,760,d.t,.3); z=1+.03*math.sin(d.t*3); c.save(); c.translate(540,800); c.scale(z,z); c.rotate(3*math.sin(d.t*2)); c.drawCircle(0,-146,46,tra(BOR,30)); c.drawCircle(0,-146,46,tra('#c9d3de',17)); H=une(caja(-230,-90,460,180,90),*[eli(l*230,m*88,112,112) for l in(-1,1) for m in(-1,1)]); c.save(); c.translate(14,22); c.drawPath(H,rel(NOC,.3)); c.restore(); P(c,H,'#ffd84a',11,(-14,-16),.84,.1); texto(c,'MI CASA',0,16,104,NOC); texto(c,'CALLE REYES 6',0,78,56,'#8a5a10'); c.restore()
        d.corazones(540,520,'casa',8,c=c)
    return r
@V.toma(nar('No le trajeron un *juguete.* Le trajeron una *familia.*'),fondo='sala',cola=.9,entra='zoom',cam=[(0.0,(0,1.08,1290)),(1.0,(0,1.30,1300))],fx=[(.0,'arpa',.8),('familia','corazon',1.1)])
def _(d):
    c=d.c; d.gente('ella',250,0,1.02,[(0,'feliz'),('familia','amor')],mi=(-140,-230),mx=-.7,my=.5,inc=-5); d.gente('nina',-210,20,.86,[(0,'feliz'),('familia','amor')],md=(150,-300),mx=.7,my=.2,inc=6); d.perro(10,44,1.0,[(0,'feliz'),('familia','risa')],raza='solovino_casa',quien='nadie',cola=1); zapato(c,-330,70,.6,-4,ZA); d.corazones(10,-470,'familia',9)
@V.toma(nar('Si tú también rescataste a *uno,* cuéntame cómo se *llama.*'),fondo='sala',cola=.8,cam=(0,1.25,1330),fx=[('llama','ding',.8)])
def _(d):
    d.perro(0,10,1.05,[(0,'ojitos'),('llama','feliz')],raza='solovino_casa',quien='nadie',cola=1)
    d.globo([('¿CÓMO SE LLAMA',88,NOC),('EL TUYO?',160,COR)],540,470,(540,800),.2,rot=-3)
if __name__=='__main__': correr(V)
