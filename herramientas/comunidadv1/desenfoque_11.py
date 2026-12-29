# desenfoque de profundidad para la foto de #11: Rolo queda nítido, el resto se desenfoca como con un lente
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 2400, 1600
base = Image.open('base.png').convert('RGB')
img = np.asarray(base).astype(np.float32) / 255
lin = np.where(img <= .04045, img / 12.92, ((img + .055) / 1.055) ** 2.4)

def Z(pts):  # puntos medidos en zoom.jpg -> foto
    return [(850 + x / 1.4, 500 + y / 1.4) for x, y in pts]
def poli(pts):
    m = Image.new('L', (W * 3, H * 3), 0)
    ImageDraw.Draw(m).polygon([(x * 3, y * 3) for x, y in pts], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255

def caja(a, r):
    c = np.cumsum(np.cumsum(np.pad(a, ((r + 1, r), (r + 1, r)), mode='edge'), 0, dtype=np.float64), 1)
    n = 2 * r + 1
    return ((c[n:, n:] - c[:-n, n:] - c[n:, :-n] + c[:-n, :-n]) / (n * n)).astype(np.float32)
def guiado(g, p, r=7, eps=2e-4):
    mg, mp = caja(g, r), caja(p, r)
    a = (caja(g * p, r) - mg * mp) / (caja(g * g, r) - mg * mg + eps)
    return np.clip(caja(a, r) * g + caja(mp - a * mg, r), 0, 1)
def morfo(a, n, f):
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(f(n))).astype(np.float32) / 255

# --- silueta de Rolo: la de la Mac menos el hombre de chaleco que venía pegado ---
frente = np.asarray(Image.open('m/frente1.png').convert('L').resize((W, H))).astype(np.float32) / 255
quitar = poli([(600, 455), (1012, 455)] + Z([(228, 80), (234, 160), (230, 240), (222, 330), (219, 420), (224, 500), (233, 560), (246, 620),
               (263, 690), (288, 740), (309, 790), (330, 850), (354, 900), (385, 945), (398, 970), (406, 1010), (414, 1050), (421, 1090),
               (428, 1140), (432, 1220), (436, 1540)]) + [(600, 1600)])
# la oreja del mismo hombre, que asoma del otro lado del brazo
oreja = poli(Z([(507, 283), (527, 286), (543, 305), (545, 350), (534, 405), (520, 432), (507, 420), (514, 380), (515, 330)]))
quitar = np.maximum(quitar, oreja)
rubia = Z([(140, 1545), (178, 1440), (230, 1350), (300, 1255), (385, 1180), (470, 1132), (560, 1112), (640, 1130), (720, 1185), (785, 1260),
           (838, 1345), (856, 1440), (845, 1545)])
rubia = [(960, 1600)] + rubia + [(1480, 1600)]
prubia = poli(rubia)
gris = img @ np.array([.299, .587, .114], np.float32)
alfa = frente * (1 - quitar)
alfa = guiado(gris, alfa)
alfa = np.clip((alfa - .18) / .68, 0, 1)
alfa = alfa * alfa * (3 - 2 * alfa)
# entre los dedos quedaba fondo nítido: ahí solo se conserva lo que tiene color de piel
piel = np.clip((img[..., 0] - img[..., 2] - .05) / .09, 0, 1) * np.clip((gris - .22) / .14, 0, 1)
dedos = poli([(1040, 90), (1360, 90), (1360, 318), (1040, 318)])
alfa = alfa * (1 - dedos * (1 - morfo(piel, 3, ImageFilter.MedianFilter)))
# costado derecho de la cabeza (mechón, pelo y oreja) que la selección automática recortaba
def O(pts):  # puntos medidos en oreja.jpg -> foto
    return [(1600 + x / 4, 600 + y / 4) for x, y in pts]
pelo = poli(O([(330, 150), (400, 120), (445, 152), (492, 205), (522, 252), (548, 300), (575, 302), (610, 272), (650, 296), (690, 330),
               (714, 372), (738, 396), (766, 422), (780, 462), (786, 525), (780, 582), (768, 628), (758, 668), (750, 725), (748, 785),
               (746, 870), (736, 945), (734, 988), (762, 994), (786, 1012), (794, 1055), (790, 1112), (772, 1170), (750, 1222),
               (722, 1264), (692, 1304), (662, 1336), (640, 1375), (450, 1375), (400, 900), (350, 420)]))
pelo_fino = guiado(gris, pelo, 4, 2e-4)
pelo_fino = np.clip((pelo_fino - .2) / .62, 0, 1) * morfo(pelo, 5, ImageFilter.MaxFilter)
alfa = np.maximum(alfa, pelo_fino)
# --- cabeza rubia en primer plano: lo que está dentro de su contorno y no es Rolo ---
fg = np.clip(guiado(gris, prubia * (1 - alfa), 5, 4e-4), 0, 1)
fg = np.clip((fg - .1) / .8, 0, 1) * (morfo(prubia, 9, ImageFilter.MaxFilter))

def disco(r):
    y, x = np.mgrid[-r - 1:r + 2, -r - 1:r + 2]
    k = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(np.float32)
    return k / k.sum()
FH, FW = H + 128, W + 128
def conv(a, r):
    k = disco(r); n = k.shape[0] // 2
    ap = np.pad(a, ((64, 64), (64, 64)), mode='reflect')
    kk = np.zeros((FH, FW), np.float32); kk[:k.shape[0], :k.shape[1]] = k
    kk = np.roll(kk, (-n, -n), (0, 1))
    return np.fft.irfft2(np.fft.rfft2(ap) * np.fft.rfft2(kk), s=(FH, FW))[64:64 + H, 64:64 + W].astype(np.float32)

# --- fondo: convolución que NO toma píxeles de Rolo ni de la cabeza de adelante (sin halos) ---
fuera = morfo(np.maximum(alfa, fg), 9, ImageFilter.MaxFilter)
peso = 1 - fuera
def fondo(r):
    den = conv(peso, r)
    num = np.dstack([conv(lin[..., i] * peso, r) for i in range(3)])
    den2 = conv(peso, 60)
    num2 = np.dstack([conv(lin[..., i] * peso, 60) for i in range(3)])
    t = np.clip(den / .12, 0, 1)[..., None]
    return num / np.maximum(den, 1e-4)[..., None] * t + num2 / np.maximum(den2, 1e-4)[..., None] * (1 - t)
radios = [13, 17, 22, 27]
capas = [fondo(r) for r in radios]
yy = np.arange(H, dtype=np.float32)
rad = np.interp(yy, [0, 420, 780, 1150, 1380, 1600], [27, 23, 15, 15, 21, 25])
out = np.zeros_like(lin)
for i in range(len(radios)):
    w = np.interp(rad, radios, [1.0 if j == i else 0.0 for j in range(len(radios))]).astype(np.float32)
    out += capas[i] * w[:, None, None]

# --- Rolo nítido, prolongado por debajo de la cabeza de adelante para que su borde suave caiga sobre el saco ---
bajo = morfo(alfa, 45, ImageFilter.MaxFilter) * morfo(fg, 3, ImageFilter.MaxFilter) * (1 - alfa)
den = conv(alfa * (1 - fg), 24)
relleno = np.dstack([conv(lin[..., i] * alfa * (1 - fg), 24) for i in range(3)]) / np.maximum(den, 1e-4)[..., None]
bajo = bajo * np.clip(den / .03, 0, 1)
out = relleno * bajo[..., None] + out * (1 - bajo[..., None])
a = alfa * (1 - fg)
a = a + bajo * 0
out = lin * a[..., None] + out * (1 - a[..., None])
# --- cabeza de adelante, desenfocada con su propio borde (pasa por delante de Rolo) ---
r = 20
A = np.clip(conv(fg, r), 0, 1)
C = np.dstack([conv(lin[..., i] * fg, r) for i in range(3)])
out = C + out * (1 - A[..., None])

out = np.clip(out, 0, 1)
srgb = np.where(out <= .0031308, out * 12.92, 1.055 * out ** (1 / 2.4) - .055)
# grano como el de la foto en lo desenfocado, para que no quede plástico
rng = np.random.default_rng(7)
grano = rng.normal(0, 1.7 / 255, (H, W)).astype(np.float32)
srgb = np.clip(srgb + grano[..., None] * (1 - a)[..., None], 0, 1)
Image.fromarray((srgb * 255 + .5).astype(np.uint8)).save('final.png')
Image.fromarray((a * 255).astype(np.uint8)).save('alfa.png')
