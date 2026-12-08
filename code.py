from PIL import Image, ImageEnhance
import random
import math
import numpy as np
chemin_image = r"C:\Users\lecor\OneDrive\Images\onizuka.jpg" #LE LIEN DE VOTRE IMAGE
image_base = Image.open(chemin_image).convert("RGB")
l, L = image_base.size

a=1.5
def effet_bombe(img, strength):
    img_copy = img.copy()
    src = img_copy.load()
    result = Image.new("RGB", (l, L))
    dst = result.load()

    cx, cy = l/ 2, L / 2
    max_radius = math.sqrt(cx**2 + cy**2)

    for y in range(L):
        for x in range(l):
            # Coordonnées normalisées
            dx = (x - cx) / cx
            dy = (y - cy) / cy
            r = math.sqrt(dx**2 + dy**2)

            # Facteur de distorsion bombée
            factor = 1 + strength * (r**2)

            # Coordonnées sources
            src_x = cx + dx * cx / factor
            src_y = cy + dy * cy / factor

            src_x = int(min(max(0, src_x), l - 1))
            src_y = int(min(max(0, src_y), L - 1))

            dst[x, y] = src[src_x, src_y]

    return result

def apply_noise(img):
    img_copi = img.copy()
    I = img_copi.load()
    for y in range(L):
        for x in range(l):
            r, g, b = I[x, y]
            bruit = random.randint(-5, 5)
            r_bruite = int(max(0, min(255, (r + bruit)*a)))
            g_bruite = int(max(0, min(255, (g + bruit)*a)))
            b_bruite = int(max(0, min(255, (b + bruit)*a)))
            I[x, y] = (r_bruite, g_bruite, b_bruite)
    return img_copi

def fine_distort_sinus(img, frame_index, total_frames):
    img_copy = img.copy()
    P = img_copy.load()
    distorted = Image.new("RGB", (l, L))
    P2 = distorted.load()

    freq = 0.1# fréquence de l'onde (plus petit = plus long)
    amplitude = 1.01  # amplitude maximale du décalage
    phase = (frame_index / total_frames) * 2 * math.pi  # animation progressive

    for y in range(L):
        offset = int(math.sin(y * freq + phase) * amplitude)
        for x in range(l):
            src_x = x + offset
            src_x = max(0, min(l - 1, src_x))
            P2[x, y] = P[src_x, y]
    return distorted

M= (1/64) * np.array([
    [0, 32, 8, 40, 2, 34, 10, 42],
    [48, 16, 56, 24, 50, 18, 58, 26],
    [12, 44, 4, 36, 14, 46, 6, 38],
    [60, 28, 52, 20, 62, 30, 54, 22],
    [3, 35, 11, 43, 1, 33, 9, 41],
    [51, 19, 59, 27, 49, 17, 57, 25],
    [15, 47, 7, 39, 13, 45, 5, 37],
    [63, 31, 55, 23, 61, 29, 53, 21]
])


def f(M, i):
    pix = np.array(i) / 255
    h, w = pix.shape
    MM = np.tile(M, (h // 8 + 1, w // 8 + 1))[:h, :w]

    result = np.zeros_like(pix)

    for y in range(h):
        for x in range(w):
            if pix[y, x] <= 0.05:
                result[y, x] = 0
            elif pix[y, x] >= MM[y, x]:
                result[y, x] = 255
            else:
                result[y, x] = 0

    resultat = result.astype(np.uint8)
    im = Image.fromarray(resultat)
    return im
# Générer les frames avec onde progressive
total_frames = 20
frames = []
for i in range(total_frames):
    noised = apply_noise(image_base)
    distorted = fine_distort_sinus(noised, i, total_frames)
    bombed=effet_bombe(distorted, strength=0.05).convert("L")
    enhanced = ImageEnhance.Contrast(bombed)
    bombed2=enhanced.enhance(1.5) #CHANGE LE CONTRASTE TRES IMPORTANT

    dit=f(M,bombed2)

    frames.append(dit)

# Sauvegarde en GIF (anima3.gif)
frames[0].save(
    "anima3.gif",
    save_all=True,
    append_images=frames[1:],
    duration=30,
    loop=0
)


