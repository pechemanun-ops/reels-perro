"""Version con VOZ + EFECTOS DE SONIDO + MUSICA DE FONDO de estrella_verde.py
Ponlo en la MISMA carpeta que estrella_verde.py y corre:
    python estrella_con_sonido.py
Salida: salida/estrella_verde_sonido.mp4
Todos los sonidos se generan con codigo (numpy), no necesitas archivos de audio."""
import os, sys, subprocess
import numpy as np
from scipy import signal
from scipy.io import wavfile
import estrella_verde as ev

ev.FUENTES[2:2] = ["/system/fonts/Roboto-Regular.ttf"]   # fuente extra para Android
SR = 44100
rng = np.random.default_rng(3)

# ---------------------------------------------------------------- sonidos basicos
def tt(d): return np.arange(int(d * SR)) / SR
def env(d, ata=0.005, cai=4.0):
    t = tt(d); return np.minimum(t / ata, 1.0) * np.exp(-cai * t)
def pasabanda(x, lo, hi): return signal.sosfilt(signal.butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def pasabajos(x, f): return signal.sosfilt(signal.butter(2, f, "lowpass", fs=SR, output="sos"), x)

def campana(f, d=2.5, vol=1.0):            # "ding" brillante
    t = tt(d); x = sum(a * np.sin(2*np.pi*f*m*t) * np.exp(-t*(2.0 + m)) for m, a in ((1, 1), (2.76, .45), (5.4, .2), (8.9, .08)))
    return vol * x * np.minimum(t / 0.004, 1)
def pop(f=600, vol=1.0):                    # burbuja corta
    t = tt(0.18); fr = f * (1 + 1.5*np.exp(-t*40)); fase = 2*np.pi*np.cumsum(fr)/SR
    return vol * np.sin(fase) * env(0.18, 0.002, 25)
def whoosh(d=1.1, vol=1.0):                 # transicion de escena
    t = tt(d); n = rng.standard_normal(len(t)); e = np.sin(np.pi * t / d) ** 2
    a = pasabanda(n * e, 250, 1800); b = pasabanda(n * e * np.linspace(0, 1, len(t)), 1800, 6000)
    x = a + 0.6 * b; return vol * x / np.abs(x).max()
def boom(vol=1.0):                          # golpe grave
    t = tt(2.2); fr = 38 + 40*np.exp(-t*6); x = np.sin(2*np.pi*np.cumsum(fr)/SR) * np.exp(-t*2.2)
    x += 0.4 * pasabajos(rng.standard_normal(len(t)), 180) * np.exp(-t*5)
    return vol * x / np.abs(x).max()
def brillos(d=1.4, vol=1.0, base=1800):     # destellos de estrella
    x = np.zeros(int(d * SR))
    for _ in range(int(d * 14)):
        i = int(rng.random() * (len(x) - SR*0.5)); f = base * 2 ** (rng.random() * 1.5)
        c = campana(f, 0.5, 0.25 + 0.3*rng.random()); x[i:i+len(c)] += c
    return vol * x / np.abs(x).max()
def negacion(vol=1.0):                      # dos tonos que bajan: "no"
    out = []
    for f, d in ((330, 0.22), (233, 0.45)):
        t = tt(d); s = np.sign(np.sin(2*np.pi*f*t)) * 0.3 + np.sin(2*np.pi*f*t)
        out.append(pasabajos(s, 1400) * env(d, 0.01, 5))
    x = np.concatenate(out); return vol * x / np.abs(x).max()
def subida(d, vol=1.0):                     # tono que sube mientras se dibuja la grafica
    t = tt(d); fr = 180 * 2 ** (2.2 * t / d); fase = 2*np.pi*np.cumsum(fr)/SR
    x = (np.sin(fase) + 0.3*np.sin(2*fase)) * np.minimum(t/0.3, 1) * np.minimum((d - t)/0.15, 1)
    return vol * x / np.abs(x).max()

def reverb(x, seg=2.0, mezcla=0.35):
    t = tt(seg); ir = rng.standard_normal(len(t)) * np.exp(-t * 3.2); ir = pasabajos(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 6
    h = signal.fftconvolve(x, ir)[:len(x)]; return x + mezcla * h / max(np.abs(h).max(), 1e-9) * np.abs(x).max()

def poner(pista, x, t):
    i = int(t * SR)
    if i >= len(pista): return
    x = x[:len(pista) - i]; pista[i:i + len(x)] += x

# ---------------------------------------------------------------- musica de fondo (ambiente espacial)
def musica(total):
    t = tt(total); x = np.zeros(len(t))
    for f, a in ((55, .3), (110, .35), (164.8, .22), (220, .16), (261.6, .1), (329.6, .07)):
        for det in (-0.12, 0.12):
            x += a * np.sin(2*np.pi*(f+det)*t + rng.random()*6.28) * (0.85 + 0.15*np.sin(2*np.pi*t*0.07 + rng.random()*6.28))
    x += 0.15 * pasabanda(rng.standard_normal(len(t)), 400, 1400) * (0.5 + 0.5*np.sin(2*np.pi*t*0.05))
    x = pasabajos(x, 1600)
    x *= np.minimum(t / 2.0, 1) * np.minimum((total - t) / 2.5, 1)
    return x / np.abs(x).max()

# ---------------------------------------------------------------- en que momento suena cada efecto
def efectos(seg, vis, total):
    p = np.zeros(int(total * SR) + SR)
    ini = {v: a for v, (a, b) in vis.items()}; dur = {v: b - a for v, (a, b) in vis.items()}
    for v in ("v2", "v3", "v4", "v5"): poner(p, whoosh(1.1, 0.55), ini[v] - 0.55)
    # v1: estrella verde que brilla y luego "no existe"
    poner(p, brillos(2.2, 0.45, 1500), 0.15); poner(p, campana(784, 2.5, 0.35), 0.2)
    poner(p, negacion(0.5), ini["v1"] + 0.6 * dur["v1"])
    # v2: cada estrella aparece con un "pop" que sube de tono, y el verde con "no"
    for i, f in enumerate((392, 440, 523, 587, 698)): poner(p, pop(f, 0.55), ini["v2"] + 0.25 + i*0.55 + 0.1)
    poner(p, negacion(0.45), ini["v2"] + 0.25 + 5*0.55 + 0.3 + 0.1)
    # v3: tono que sube mientras se dibuja la grafica, ding en el pico, brillo en "blanco"
    tb = next(s["ini"] for s in seg if s["id"] == "v3b") - ini["v3"]
    dibujo = tb * 0.9; poner(p, subida(dibujo, 0.22), ini["v3"])
    obj = (ev.LAM_PICO - ev.L0) / (ev.L1 - ev.L0); xs = np.linspace(0, 1, 2001)
    t_pico = xs[np.argmax(np.array([ev.suav(x) for x in xs]) >= obj)] * dibujo
    poner(p, campana(1046, 2.0, 0.5), ini["v3"] + t_pico)
    poner(p, brillos(1.6, 0.4, 2200), ini["v3"] + tb + 0.3); poner(p, campana(659, 2.5, 0.35), ini["v3"] + tb + 0.35)
    # v4: golpe grave al aparecer la nebulosa y ding en la etiqueta
    poner(p, boom(0.75), ini["v4"] + 0.05); poner(p, campana(880, 2.5, 0.4), ini["v4"] + 1.25)
    # v5: pops de las estrellas, "no" en la verde, campanas finales en la pregunta
    for i, f in enumerate((392, 440, 523, 587, 698)): poner(p, pop(f, 0.5), ini["v5"] + 0.3 + i*0.25 + 0.1)
    poner(p, negacion(0.4), ini["v5"] + 0.3 + 5*0.25 + 0.1)
    for k, f in enumerate((523, 659, 784, 1046)): poner(p, campana(f, 2.5, 0.3), ini["v5"] + 0.45*dur["v5"] + k*0.12)
    return reverb(p)

# ---------------------------------------------------------------- voz
def leer_mp3(ruta):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)

def pista_voz(seg, n):
    v = np.zeros(n)
    for i, s in enumerate(seg): poner(v, leer_mp3(f"audio/seg{i}.mp3"), s["ini"] + 0.1)
    return v / max(np.abs(v).max(), 1e-9)

def mezclar(seg, vis, total, con_voz):
    sfx = efectos(seg, vis, total); n = len(sfx)
    mus = np.zeros(n); m = musica(total); mus[:len(m)] = m
    if con_voz:
        voz = pista_voz(seg, n)
        e = pasabajos(np.abs(voz), 4); e = e / max(e.max(), 1e-9)          # baja la musica cuando hay voz
        duck = 1 - 0.55 * np.clip(e * 3, 0, 1)
        mezcla = 1.0 * voz + 0.35 * sfx + 0.14 * mus * duck
    else:
        mezcla = 0.75 * sfx + 0.20 * mus
    mezcla = mezcla[:int(total * SR)]
    mezcla = np.tanh(mezcla * 1.1) / np.tanh(1.1)                            # limitador suave
    mezcla = mezcla / np.abs(mezcla).max() * 0.92
    wavfile.write("audio/mezcla.wav", SR, (mezcla * 32767).astype(np.int16))

# ---------------------------------------------------------------- render
def main():
    os.makedirs("audio", exist_ok=True); os.makedirs("salida", exist_ok=True)
    durs = ev.generar_voz()
    if not durs:
        print("\n*** OJO: NO HUBO VOZ (revisa internet / edge-tts). Se hace con efectos y musica solamente. ***\n")
    seg, vis, total = ev.calcular_tiempos(durs)
    print(f"Duracion: {total:.1f} s")
    print("Creando efectos y musica..."); mezclar(seg, vis, total, bool(durs))
    tmp = "salida/_parcial.mp4"; n = int(total * ev.FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ev.W}x{ev.H}", "-r", str(ev.FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(ev.hacer_frame(i / ev.FPS, seg, vis, total).tobytes())
        if i % 150 == 0: print(f"cuadro {i}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    if ff.returncode != 0: sys.exit("Fallo ffmpeg al renderizar.")
    final = "salida/estrella_verde_sonido.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", "audio/mezcla.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
    os.remove(tmp)
    print("LISTO:", final)

if __name__ == "__main__": main()
