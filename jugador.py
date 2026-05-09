# jugador.py - Define la clase Jugador (el usuario que controla el juego).
# El jugador tiene un nombre, un avatar y una lista de personajes.
# Durante la batalla, solo usa los 3 personajes que eligió en pantalla_seleccion.

# Los 3 avatares disponibles para que el jugador elija en la configuración
AVATARES = ["Guardián de Fuego", "Guardián de Hielo", "Guardián de Sombra"]


class Jugador:

    # Se crea cuando el jugador termina la pantalla de configuración
    def __init__(self, nombre, avatar, personajes):
        self.nombre   = nombre      # Nombre que escribió el jugador
        self.avatar   = avatar      # Avatar elegido (uno de los 3 de AVATARES)
        self.personajes         = personajes  # Roster completo: empieza con 3, crece al capturar
        self.personajes_batalla = []          # Los 3 elegidos para la batalla actual (se asigna en pantalla_seleccion)
        self.puntaje            = 0           # Sube en 1 cada vez que se captura un personaje

        # El personaje activo al inicio es el primero del equipo
        self.personaje_activo = self.personajes[0]

    # Devuelve True si el jugador tiene al menos un personaje vivo.
    # Durante la batalla revisa solo los 3 del equipo de batalla.
    # Fuera de batalla (aún no eligió equipo), revisa el roster completo.
    def tiene_personajes_vivos(self):
        # Si ya se asignó un equipo de batalla, revisamos solo esos 3
        equipo = self.personajes_batalla if self.personajes_batalla else self.personajes
        for p in equipo:
            if p.esta_vivo():
                return True
        return False

    # El jugador captura un personaje del Hollow (ocurre cuando le hace KO)
    # Se llama desde batalla.py
    def capturar_personaje(self, personaje):
        personaje.restaurar_vida()         # Le devuelve toda la vida al capturarlo
        self.personajes.append(personaje)  # Se agrega al roster completo del jugador
        self.puntaje += 1                  # +1 punto por captura (Requisito 04)
