# imagenes.py - Utilidad para cargar y redimensionar imágenes del juego.
# Tkinter soporta PNG de forma nativa (sin librerías externas) usando tk.PhotoImage.
# Para redimensionar usamos subsample(), que reduce la imagen por un factor entero.

import os
import tkinter as tk

# Carpeta raíz del proyecto — calculada a partir de la ubicación de este archivo
_BASE = os.path.dirname(os.path.abspath(__file__))

# Diccionario: nombre del personaje → ruta completa del archivo PNG
# Se usa en pantalla_config, pantalla_seleccion, pantalla_mapa y pantalla_batalla
IMAGENES_PERSONAJES = {
    "HERCULES":          os.path.join(_BASE, "imagenes", "personajes", "hercules.png"),
    "MAUI":              os.path.join(_BASE, "imagenes", "personajes", "maui.png"),
    "ELSA":              os.path.join(_BASE, "imagenes", "personajes", "elsa.png"),
    "STITCH":            os.path.join(_BASE, "imagenes", "personajes", "stitch.png"),
    "BUZZ LIGHTYEAR":    os.path.join(_BASE, "imagenes", "personajes", "buzz.png"),
    "SULLEY":            os.path.join(_BASE, "imagenes", "personajes", "sulley.png"),
    "BAYMAX":            os.path.join(_BASE, "imagenes", "personajes", "baymax.png"),
    "WALL-E":            os.path.join(_BASE, "imagenes", "personajes", "wall-e.png"),
    "WOODY":             os.path.join(_BASE, "imagenes", "personajes", "woody.png"),
    "URSULA":            os.path.join(_BASE, "imagenes", "personajes", "ursula.png"),
    "MULAN":             os.path.join(_BASE, "imagenes", "personajes", "mulan.png"),
    "SIMBA":             os.path.join(_BASE, "imagenes", "personajes", "simba.png"),
    "MERIDA":            os.path.join(_BASE, "imagenes", "personajes", "merida.png"),
    "RAPUNZEL":          os.path.join(_BASE, "imagenes", "personajes", "rapunzel.png"),
    "RAYO MCQUEEN":      os.path.join(_BASE, "imagenes", "personajes", "rayo.png"),
}

# Diccionario: nombre del hollow → ruta completa del archivo PNG
# Se usa en pantalla_mapa (nodos del mapa) y pantalla_batalla (título)
IMAGENES_HOLLOWS = {
    "Scar":        os.path.join(_BASE, "imagenes", "hollows", "scar.png"),
    "Randall":     os.path.join(_BASE, "imagenes", "hollows", "randall.png"),
    "Hans":        os.path.join(_BASE, "imagenes", "hollows", "hans.png"),
    "Chick Hicks": os.path.join(_BASE, "imagenes", "hollows", "chick.png"),
    "Tamatoa":     os.path.join(_BASE, "imagenes", "hollows", "tamatoa.png"),
}

# Diccionario: nombre del avatar → ruta completa del archivo PNG
# Se usa en pantalla_config (selección) y pantalla_batalla (título)
IMAGENES_AVATARES = {
    "Guardián de Fuego":  os.path.join(_BASE, "imagenes", "avatares", "fuego.png"),
    "Guardián de Hielo":  os.path.join(_BASE, "imagenes", "avatares", "hielo.png"),
    "Guardián de Sombra": os.path.join(_BASE, "imagenes", "avatares", "sombra.png"),
}


def cargar_imagen(ruta, tamanio=80):
    """
    Carga un PNG y lo reduce hasta que su lado mayor quede cerca de 'tamanio' píxeles.
    Usa subsample(factor) de Tkinter — solo acepta factores enteros (1, 2, 3...).
    Devuelve None si el archivo no existe o hay error, para que la UI funcione sin imagen.
    """
    # Si no hay ruta o el archivo no existe, devolvemos None sin error
    if ruta is None or not os.path.exists(ruta):
        return None
    try:
        foto = tk.PhotoImage(file=ruta)

        # Calculamos el factor de reducción para que el lado mayor quede ~tamanio píxeles
        lado_mayor = max(foto.width(), foto.height())
        factor = max(1, round(lado_mayor / tamanio))

        # Solo reducimos si el factor es mayor a 1 (la imagen es más grande que tamanio)
        if factor > 1:
            foto = foto.subsample(factor, factor)

        return foto
    except Exception:
        # Si hay cualquier error de carga, devolvemos None para no romper la UI
        return None
