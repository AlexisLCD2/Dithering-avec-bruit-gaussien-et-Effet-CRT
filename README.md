# Dithering ordonné et effet CRT

Ce script Python transforme une image statique (PNG ou JPG) en **GIF animé en noir et blanc**, tramé et déformé dans le style de *Critters For Sale*.

![Exemple](chemin/vers/ton_exemple.gif)

## Principe

Pour chacune des 20 images du GIF, le script applique dans l'ordre :

1. **Bruit aléatoire** sur les pixels, avec un gain de luminosité (`a`)
2. **Distorsion sinusoïdale** : un léger décalage horizontal des lignes, qui change à chaque image pour donner l'effet de tremblement CRT
3. **Effet bombé** : déformation en barillet de l'écran
4. **Passage en niveaux de gris** et augmentation du contraste
5. **Dithering ordonné** avec une matrice de Bayer 8×8 (noir ou blanc uniquement)

Les images sont ensuite assemblées en GIF avec Pillow.

## Prérequis

- Python 3.8 ou plus récent
- Pillow et numpy :

```bash
pip install pillow numpy
```

## Utilisation

1. Clone le dépôt :

```bash
git clone https://github.com/AlexisLCD2/Dithering-avec-bruit-gaussien-et-Effet-CRT.git
cd Dithering-avec-bruit-gaussien-et-Effet-CRT
```

2. Ouvre `code.py` et modifie le chemin de ton image en haut du fichier :

```python
chemin_image = r"C:\chemin\vers\ton_image.jpg"
```

3. Lance le script :

```bash
python code.py
```

4. Le GIF `anima3.gif` est créé dans le dossier du script.

## Paramètres modifiables

| Variable | Où | Rôle | Valeur par défaut |
|---|---|---|---|
| `chemin_image` | début du fichier | Image à convertir | à renseigner |
| `a` | début du fichier | Gain de luminosité appliqué avec le bruit | `1.5` |
| `strength` | `effet_bombe(...)` | Intensité de l'effet bombé | `0.05` |
| `freq` | `fine_distort_sinus` | Fréquence de l'onde de distorsion | `0.1` |
| `amplitude` | `fine_distort_sinus` | Amplitude du décalage des lignes | `1.01` |
| `enhance(...)` | boucle principale | **Contraste** : le réglage le plus important | `1.5` |
| `total_frames` | boucle principale | Nombre d'images du GIF | `20` |
| `duration` | `save(...)` | Durée d'une image en ms | `30` |

## Remarques

- Le traitement se fait pixel par pixel en Python pur, donc il est lent sur les grandes images. Redimensionner l'image avant le traitement accélère beaucoup le script.
- Les pixels de luminosité inférieure à 0,05 sont forcés au noir.

## Auteur

Alexis LECORDIER ([@AlexisLCD2](https://github.com/AlexisLCD2))

<img width="420" height="315" alt="anima3" src="https://github.com/user-attachments/assets/c24ee934-77cc-4825-b99e-bac998b5fdf0" />
