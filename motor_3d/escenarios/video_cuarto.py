import subprocess, numpy as np, math
from PIL import Image, ImageFilter
import cuartos, sys
FN = getattr(cuartos, sys.argv[1])
W, H, FPS, N = 1080, 1920, 30, 30
S = 2048
cielo = np.linspace(0, 1, S)[:, None, None]
sky = (np.array([0.98, 0.9, 0.78])[None, None] * (1 - cielo) + np.array([0.95, 0.8, 0.65])[None, None] * cielo) * 255
sky = np.repeat(sky, S, 1).astype(np.uint8)
pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.05:d=1", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", sys.argv[1] + "_1s.mp4"], stdin=subprocess.PIPE)
for f in range(N):
    t = f / (N - 1); e = t * t * (3 - 2 * t)
    cuartos.render(FN, t, "fr_" + sys.argv[1] + ".png")
    a = np.asarray(Image.open("fr_" + sys.argv[1] + ".png").convert("RGB")).copy()
    bg = np.maximum(a[:, 2:6].astype(int).mean(1), a[:, -6:-2].astype(int).mean(1))[:, None, :]
    a[:60, :240] = bg[:60].astype(np.uint8)
    m = (np.abs(a.astype(int) - bg).sum(2) > 16).astype(np.float32)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[..., None] / 255
    img = (a * m + sky * (1 - m)).astype(np.uint8)
    cx = 1024; cy = 1180 - 120 * e
    cw = 560 + 620 * e; ch = cw * H / W
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    fr = Image.fromarray(img).crop(tuple(int(v) for v in box)).resize((W, H), Image.LANCZOS)
    pr.stdin.write(fr.tobytes())
pr.stdin.close(); pr.wait()
