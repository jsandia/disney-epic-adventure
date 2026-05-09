# pantalla_mapa.py - Pantalla del mapa de los Hollows (Requisito 01).
# Muestra 5 nodos conectados en zigzag. El color del nodo indica el estado:
#   Verde  (✓) → Hollow ya derrotado
#   Dorado (►) → Hollow actual (el próximo combate)
#   Gris   (N) → Hollow aún no alcanzado
#
# El jugador solo puede combatir contra el hollow actual (hollow_actual_idx).
# Esto cumple "el jugador solo se puede mover entre las 5 ubicaciones".

import tkinter as tk
from imagenes import cargar_imagen, IMAGENES_PERSONAJES, IMAGENES_HOLLOWS


class PantallaMapa(tk.Frame):

    def __init__(self, root, app):
        super().__init__(root, bg="#c8eeff")
        self.app = app
        self.fotos_equipo = []  # referencias a imágenes del equipo del jugador
        self.fotos_nodos  = []  # referencias a imágenes de los hollows en el canvas
        self._construir_ui()

    def _construir_ui(self):
        jugador = self.app.jugador

        # Suelo decorativo al fondo
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")

        # Panel inferior: equipo actual del jugador (todos sus personajes capturados)
        frame_equipo = tk.Frame(self, bg="#c8eeff")
        frame_equipo.pack(side="bottom", pady=6)

        tk.Label(frame_equipo, text="Tu equipo:",
                 font=("Courier", 17, "bold"),
                 bg="#c8eeff", fg="#1a1060").grid(row=0, column=0,
                                                  columnspan=5, sticky="w",
                                                  padx=8)

        # Mostramos los personajes en filas de 5, en verde si están vivos y rojo si están KO
        POR_FILA = 5
        for i, p in enumerate(jugador.personajes):
            fila    = (i // POR_FILA) + 1   # +1 para dejar la fila 0 al título
            columna = i % POR_FILA
            color   = "#2e7d32" if p.esta_vivo() else "#c62828"  # verde vivo, rojo KO

            foto = cargar_imagen(IMAGENES_PERSONAJES.get(p.nombre), 48)
            self.fotos_equipo.append(foto)

            kwargs = dict(text=f"  {p.nombre}  {p.hp}/{p.hp_max}",
                          font=("Courier", 13), bg="#c8eeff", fg=color)
            if foto:
                kwargs["image"]    = foto
                kwargs["compound"] = "left"

            tk.Label(frame_equipo, **kwargs).grid(row=fila, column=columna,
                                                   padx=6, pady=1, sticky="w")

        # Botón COMBATIR — lleva a la selección de equipo antes de la batalla
        hollow_actual = self.app.hollows[self.app.hollow_actual_idx]
        frame_btn = tk.Frame(self, bg="#c8eeff")
        frame_btn.pack(side="bottom", pady=12)

        lbl_combatir = tk.Label(frame_btn,
                                text=f"  COMBATIR: {hollow_actual.nombre}  ",
                                font=("Courier", 23, "bold"),
                                bg="#f9a825", fg="#1a1060",
                                padx=20, pady=12, cursor="hand2")
        lbl_combatir.pack()
        # Va a pantalla_seleccion (no directo a batalla) para que el jugador elija equipo
        lbl_combatir.bind("<Button-1>", lambda e: self.app.mostrar_seleccion())
        lbl_combatir.bind("<Enter>",    lambda e: lbl_combatir.config(bg="#e65100"))
        lbl_combatir.bind("<Leave>",    lambda e: lbl_combatir.config(bg="#f9a825"))

        # Título y datos del jugador (nombre, avatar, puntaje)
        tk.Label(self, text="MAPA DE LOS HOLLOWS",
                 font=("Courier", 49, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(pady=(20, 2))

        tk.Label(self,
                 text=f"{jugador.nombre}  |  {jugador.avatar}  |  Puntaje: {jugador.puntaje}",
                 font=("Courier", 17),
                 bg="#c8eeff", fg="#1a1060").pack(pady=(0, 10))

        # Canvas donde se dibuja el mapa con los 5 nodos y el camino en zigzag
        canvas = tk.Canvas(self, bg="#c8eeff",
                           width=1050, height=290,
                           highlightthickness=0)
        canvas.pack()

        self._dibujar_mapa(canvas)

    def _dibujar_mapa(self, canvas):
        # Dibuja los 5 nodos del mapa y las líneas que los conectan.
        # Los colores y símbolos dependen del estado de cada hollow.
        idx_actual = self.app.hollow_actual_idx

        TAM = 90  # Tamaño del lado de cada nodo cuadrado, en píxeles

        # Posiciones (x, y) de la esquina superior izquierda de cada nodo.
        # El zigzag alterna entre y=30 (arriba) y y=150 (abajo).
        posiciones = [
            (60,  30),   # Hollow 1 — arriba izquierda
            (255, 150),  # Hollow 2 — abajo
            (450, 30),   # Hollow 3 — arriba centro
            (645, 150),  # Hollow 4 — abajo
            (840, 30),   # Hollow 5 — arriba derecha
        ]

        self.fotos_nodos = []

        # Dibujamos las líneas del camino PRIMERO para que queden detrás de los nodos
        for i in range(len(posiciones) - 1):
            x1 = posiciones[i][0]   + TAM // 2   # Centro horizontal del nodo actual
            y1 = posiciones[i][1]   + TAM // 2   # Centro vertical del nodo actual
            x2 = posiciones[i+1][0] + TAM // 2
            y2 = posiciones[i+1][1] + TAM // 2
            canvas.create_line(x1, y1, x2, y2,
                               width=8, fill="#1a1060",
                               capstyle="round")

        # Dibujamos los nodos ENCIMA del camino
        for i, (x, y) in enumerate(posiciones):
            hollow = self.app.hollows[i]

            # Color y símbolo según el estado del hollow
            if i < idx_actual:
                # Ya derrotado
                color_nodo  = "#2e7d32"   # Verde oscuro
                color_texto = "white"
                simbolo     = "✓"
            elif i == idx_actual:
                # Es el hollow que se debe combatir ahora
                color_nodo  = "#f9a825"   # Dorado
                color_texto = "#1a1060"
                simbolo     = "►"
            else:
                # Todavía no se puede combatir contra este hollow
                color_nodo  = "#37474f"   # Gris oscuro
                color_texto = "white"
                simbolo     = str(i + 1)  # Número del nodo

            # Cuadrado del nodo
            canvas.create_rectangle(x, y, x + TAM, y + TAM,
                                    fill=color_nodo,
                                    outline="#1a1060", width=3)

            # Intentamos mostrar la imagen del hollow dentro del nodo
            foto = cargar_imagen(IMAGENES_HOLLOWS.get(hollow.nombre), TAM - 4)
            self.fotos_nodos.append(foto)

            if foto:
                # Imagen centrada en el nodo
                canvas.create_image(x + TAM // 2, y + TAM // 2, image=foto)
                # Símbolo pequeño en la esquina superior derecha
                canvas.create_text(x + TAM - 8, y + 10,
                                   text=simbolo,
                                   font=("Courier", 14, "bold"),
                                   fill=color_texto)
            else:
                # Sin imagen: símbolo grande en el centro del nodo
                canvas.create_text(x + TAM // 2, y + TAM // 2,
                                   text=simbolo,
                                   font=("Courier", 39, "bold"),
                                   fill=color_texto)

            # Nombre del hollow debajo del nodo
            canvas.create_text(x + TAM // 2, y + TAM + 20,
                               text=hollow.nombre,
                               font=("Courier", 16, "bold"),
                               fill="#1a1060")

            # Ciudad del hollow
            canvas.create_text(x + TAM // 2, y + TAM + 38,
                               text=f"({hollow.ciudad})",
                               font=("Courier", 13),
                               fill="#37474f")
