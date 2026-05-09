# main.py - Punto de entrada del juego. Aquí corre todo.
# La clase App es el "cerebro" del juego: guarda el estado global y controla
# qué pantalla se muestra en cada momento.
#
# Flujo de pantallas:
# PantallaMenu → PantallaConfig → PantallaMapa → PantallaSeleccion
#             → PantallaBatalla → (PantallaMapa o PantallaVictoria)

import tkinter as tk
from personaje import cargar_personajes
from hollow import Hollow, HOLLOWS_INFO
from pantalla_menu import PantallaMenu
from pantalla_about import PantallaAbout
from pantalla_config import PantallaConfig
from pantalla_mapa import PantallaMapa
from pantalla_seleccion import PantallaSeleccion
from pantalla_batalla import PantallaBatalla
from pantalla_victoria import PantallaVictoria


class App:

    def __init__(self):
        # Creamos la ventana principal de Tkinter
        self.root = tk.Tk()
        self.root.title("Disney's Epic Adventure")
        self.root.geometry("1100x800")
        self.root.resizable(False, False)
        self.root.configure(bg="#c8eeff")

        # ===== Estado global del juego =====
        # Todas las pantallas reciben 'app' como parámetro y acceden a estos datos.
        self.todos_los_personajes = cargar_personajes()  # Los 15 personajes cargados del .txt
        self.jugador              = None  # Se crea en PantallaConfig al hacer clic en SIGUIENTE
        self.hollows              = []    # Lista con los 5 objetos Hollow (se llena en crear_hollows)
        self.hollow_actual_idx    = 0     # Índice del Hollow que se debe combatir (0 al 4)

        self.pantalla_actual = None  # Referencia a la pantalla visible en este momento

        # Arrancamos mostrando el menú principal
        self.mostrar_menu()

    # Pantalla 1 — Menú principal (INICIAR / ABOUT / SALIR)
    def mostrar_menu(self):
        self.hollow_actual_idx = 0  # Reiniciamos el progreso si el jugador vuelve al menú
        self._cambiar_pantalla(PantallaMenu(self.root, self))

    # Pantalla 2 — Información del proyecto
    def mostrar_about(self):
        self._cambiar_pantalla(PantallaAbout(self.root, self))

    # Pantalla 3 — Configuración: nombre, avatar y 3 personajes iniciales
    def mostrar_config(self):
        self._cambiar_pantalla(PantallaConfig(self.root, self))

    # Pantalla 4 — Mapa de los 5 Hollows con progreso del jugador
    def mostrar_mapa(self):
        self._cambiar_pantalla(PantallaMapa(self.root, self))

    # Pantalla 5 — Selección del equipo de batalla (3 personajes del roster)
    def mostrar_seleccion(self):
        self._cambiar_pantalla(PantallaSeleccion(self.root, self))

    # Pantalla 6 — Combate por turnos contra el Hollow actual
    def mostrar_batalla(self):
        hollow = self.hollows[self.hollow_actual_idx]
        self._cambiar_pantalla(PantallaBatalla(self.root, self, hollow))

    # Pantalla 7 — Victoria final (derrotó a los 5 Hollows)
    def mostrar_victoria(self):
        self._cambiar_pantalla(PantallaVictoria(self.root, self))

    # Destruye la pantalla visible y muestra la nueva en su lugar.
    # Así solo hay UNA pantalla activa a la vez (no se apilan).
    def _cambiar_pantalla(self, nueva_pantalla):
        if self.pantalla_actual is not None:
            self.pantalla_actual.destroy()  # Libera memoria de la pantalla anterior
        self.pantalla_actual = nueva_pantalla
        self.pantalla_actual.pack(fill="both", expand=True)

    # Crea los 5 Hollows, cada uno con 3 personajes que el jugador NO eligió.
    # Se llama desde PantallaConfig al confirmar la selección inicial.
    def crear_hollows(self):
        # Filtramos los personajes que el jugador ya tomó
        disponibles = []
        for p in self.todos_los_personajes:
            if p not in self.jugador.personajes:
                disponibles.append(p)

        # Cada Hollow elige 3 personajes al azar de los disponibles (en su __init__)
        self.hollows = []
        for info in HOLLOWS_INFO:
            h = Hollow(info["nombre"], info["ciudad"], disponibles)
            self.hollows.append(h)

    # Inicia el bucle principal de Tkinter (espera eventos del usuario)
    def run(self):
        self.root.mainloop()


# Solo ejecutamos si corremos este archivo directamente (no si lo importan)
if __name__ == "__main__":
    app = App()
    app.run()
