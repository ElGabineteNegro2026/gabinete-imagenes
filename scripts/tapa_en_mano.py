"""Cambia la tapa de un vídeo de «libro en la mano» por la cubierta nueva (31-12-2026).
Localiza la cubierta antigua en cada fotograma (homografía) y pinta encima el interior del marco de la nueva, con la luz del vídeo.
Los dedos solo tocan el marco, que es igual en las dos. Requiere opencv-python-headless.
Uso: python3 scripts/tapa_en_mano.py"""
import subprocess
import cv2
import numpy as np
from estilo import RECURSOS

M = RECURSOS / "en-mano"
VIEJA, NUEVA = RECURSOS / "3d" / "el-fantasma-de-la-opera_frente_hd.jpg", RECURSOS / "3d" / "el-fantasma-de-la-opera_frente.jpg"
ENT, SAL = M / "el-fantasma-de-la-opera.mp4", M / "el-fantasma-de-la-opera_tg.mp4"
W, H, FPS = 1080, 1920, 24


def marco(im):
    """Rectángulo exterior del marco de bronce (primer y último píxel claro por filas y columnas)."""
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) > 62
    x, y = np.where(g.mean(0) > 0.35)[0], np.where(g.mean(1) > 0.35)[0]
    return x[0], y[0], x[-1], y[-1]


vieja, nueva = cv2.imread(str(VIEJA)), cv2.imread(str(NUEVA))
a, b = marco(vieja), marco(nueva)
print("marcos", vieja.shape, a, nueva.shape, b)
esq = lambda r: np.float32([[r[0], r[1]], [r[2], r[1]], [r[2], r[3]], [r[0], r[3]]])
hv, wv = vieja.shape[:2]
nueva_v = cv2.warpPerspective(nueva, cv2.getPerspectiveTransform(esq(b), esq(a)), (wv, hv), flags=cv2.INTER_AREA)
mx, my = int((a[2] - a[0]) * 0.075), int((a[3] - a[1]) * 0.05)
masc = np.zeros((hv, wv), np.float32)
masc[a[1] + my:a[3] - my, a[0] + mx:a[2] - mx] = 1
masc = cv2.GaussianBlur(masc, (0, 0), 9)
sift = cv2.SIFT_create(6000)
gv = cv2.cvtColor(vieja, cv2.COLOR_BGR2GRAY)
kv, dv = sift.detectAndCompute(gv, None)
crudo = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(ENT), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       stdout=subprocess.PIPE, check=True).stdout
cl = np.frombuffer(crudo, np.uint8).reshape(-1, H, W, 3)
Hs, n_in = [], []
for f in cl:
    k, d = sift.detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), None)
    m = [p for p, q in cv2.BFMatcher().knnMatch(dv, d, k=2) if p.distance < 0.75 * q.distance]
    h, ok = cv2.findHomography(np.float32([kv[p.queryIdx].pt for p in m]), np.float32([k[p.trainIdx].pt for p in m]), cv2.RANSAC, 3)
    Hs.append(cv2.perspectiveTransform(esq(a)[None], h)[0]); n_in.append(int(ok.sum()))
Hs = np.array(Hs)
print("puntos por fotograma (mín, mediana):", min(n_in), int(np.median(n_in)))
suav = np.stack([sum(np.exp(-(j - i) ** 2 / 2) * Hs[j] for j in range(max(0, i - 3), min(len(Hs), i + 4))) /
                 sum(np.exp(-(j - i) ** 2 / 2) for j in range(max(0, i - 3), min(len(Hs), i + 4))) for i in range(len(Hs))])
print("temblor corregido (px, máx):", float(np.abs(suav - Hs).max()))
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", str(SAL)], stdin=subprocess.PIPE)
for f, q in zip(cl, suav):
    h = cv2.getPerspectiveTransform(esq(a), np.float32(q))
    v = cv2.warpPerspective(cv2.GaussianBlur(vieja, (0, 0), 1.0), h, (W, H)).astype(np.float32)
    n = cv2.warpPerspective(cv2.GaussianBlur(nueva_v, (0, 0), 1.0), h, (W, H)).astype(np.float32)
    k = cv2.warpPerspective(masc, h, (W, H))
    F = f.astype(np.float32)
    zona = k > 0.95
    out = np.empty_like(F)
    for c in range(3):  # luz del vídeo: ajuste lineal global + brillo local suave
        g, o = np.polyfit(v[..., c][zona][::20], F[..., c][zona][::20], 1)
        peq = lambda x: cv2.GaussianBlur(cv2.resize(x, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 7.5)
        resto = cv2.resize(peq((F[..., c] - (g * v[..., c] + o)) * k) / np.maximum(peq(k), 0.05), (W, H), interpolation=cv2.INTER_LINEAR)
        out[..., c] = g * n[..., c] + o + resto
    ff.stdin.write(np.clip(F * (1 - k[..., None]) + out * k[..., None], 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait()
print("guardado", SAL.name, len(cl))
