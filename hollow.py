# hollow.py - Define la clase Hollow (el enemigo del juego).
# Hay 5 Hollows en total, cada uno con nombre y ciudad Disney.
# El Hollow tiene 3 personajes aleatorios asignados al inicio del juego.
# Sus decisiones en batalla son completamente aleatorias (Requisito 02).

import random


# Lista fija de los 5 Hollows del juego (nombre y ciudad de origen)
HOLLOWS_INFO = [
    {"nombre": "Scar",        "ciudad": "Pride Rock"},
    {"nombre": "Randall",     "ciudad": "Monstropolis"},
    {"nombre": "Hans",        "ciudad": "Arendelle"},
    {"nombre": "Chick Hicks", "ciudad": "Radiator Springs"},
    {"nombre": "Tamatoa",     "ciudad": "Motunui"},
]


class Hollow:

    # Recibe el nombre, ciudad, y la lista de personajes disponibles
    # (ya excluye los personajes que eligió el jugador en la configuración)
    def __init__(self, nombre, ciudad, personajes_disponibles):
        self.nombre = nombre
        self.ciudad = ciudad

        # Elige 3 personajes al azar de los disponibles (sin repetir)
        self.personajes = random.sample(personajes_disponibles, 3)

        # El personaje activo empieza siendo el primero de la lista
        self.personaje_activo = self.personajes[0]

    # Devuelve True si el Hollow tiene al menos un personaje vivo
    def tiene_personajes_vivos(self):
        for p in self.personajes:
            if p.esta_vivo():
                return True
        return False

    # El Hollow decide qué hacer en su turno, completamente al azar.
    # 70% de probabilidad de atacar, 30% de cambiar personaje.
    # Esto cumple el Requisito 02: "el Hollow actúa completamente aleatorio".
    def decidir_accion(self):
        numero = random.random()  # Genera un número entre 0.0 y 1.0
        if numero < 0.7:
            return "atacar"
        else:
            return "cambiar"

    # Cambia el personaje activo por otro vivo, elegido al azar.
    # Esta versión no imprime nada — es la que usa la GUI.
    def cambiar_personaje_auto(self):
        # Lista de personajes vivos que NO son el activo actual
        disponibles = []
        for p in self.personajes:
            if p.esta_vivo() and p != self.personaje_activo:
                disponibles.append(p)

        # Si hay opciones, cambia al azar
        if len(disponibles) > 0:
            self.personaje_activo = random.choice(disponibles)
