# mapa de riego: se calca del que trae la placa de la tecla 1 (img/rapido/riego-v1.webp) y se repinta (sin IA)
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB')
a = np.asarray(im).astype(float)
R, G, B = a[..., 0], a[..., 1], a[..., 2]
L = a.mean(axis=2)
H, W = L.shape
yy, xx = np.mgrid[0:H, 0:W]
teal = (G > 120) & (B > 120) & (R < 110) & (G - R > 60)
rojo = (R > 170) & (G < 150) & (B < 140)
gris = (np.abs(R - G) < 12) & (np.abs(G - B) < 12) & (L > 90) & (L < 165) & (xx > 440) & (yy > 980) & (yy < 1235)

def morfo(m, n, f):
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(f(n))) > 127

cerca = morfo(morfo(teal, 61, ImageFilter.MaxFilter), 61, ImageFilter.MinFilter)
relleno = teal | ((rojo | gris) & cerca)
# lo que tapaban los rótulos de la placa: se completa a mano (relleno y borde)
def poligono(pts):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return np.asarray(m) > 127
def linea(pts, ancho=11):
    m = Image.new('L', (W * 3, H * 3), 0); ImageDraw.Draw(m).line([(x * 3, y * 3) for x, y in pts], fill=255, width=ancho * 3, joint='curve')
    return np.asarray(m.resize((W, H), Image.LANCZOS)) / 255
tapado = morfo(rojo | gris, 11, ImageFilter.MaxFilter)
relleno = relleno | poligono([(590, 968), (700, 968), (720, 990), (700, 1040), (682, 1068), (640, 1095), (590, 1095)]) | poligono([(434, 1148), (512, 1084), (590, 1098), (628, 1110), (560, 1170), (500, 1226), (474, 1242), (434, 1232)])
relleno = morfo(relleno, 5, ImageFilter.MaxFilter)
bordes = np.maximum(linea([(718, 988), (708, 1022), (690, 1062), (660, 1080), (632, 1104)]), np.maximum(linea([(634, 1104), (600, 1138), (560, 1170), (500, 1226), (470, 1244)]), linea([(401, 1121), (436, 1150), (514, 1082)])))
bordes = np.maximum(bordes, linea([(716, 988), (736, 992), (756, 982)]))

en_tarjeta = (xx < 262) & (yy > 915) & (yy < 1560)
alfa = np.where(en_tarjeta, np.clip((208 - L) / 55, 0, 1), np.clip((215 - L) / 120, 0, 1))
alfa[(B - R <= 10) | teal | tapado] = 0
alfa = np.maximum(alfa, bordes)

out = np.zeros((H, W, 4))
verde = np.array([23, 224, 104])
out[relleno] = [*verde, 255]
base_a = out[..., 3] / 255
fa = alfa + base_a * (1 - alfa)
blanco = np.array([255, 255, 255])
rgb = (blanco * alfa[..., None] + out[..., :3] * (base_a * (1 - alfa))[..., None]) / np.maximum(fa, 1e-6)[..., None]
out = np.dstack([rgb, fa * 255]).astype(np.uint8)
Image.fromarray(out).save(sys.argv[2], 'WEBP', quality=92, method=6)
