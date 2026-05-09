# pantalla_victoria.py - Pantalla final cuando el jugador derrota a los 5 Hollows.
# Se muestra desde App.mostrar_victoria() en main.py.

import tkinter as tk


class PantallaVictoria(tk.Frame):

    def __init__(self, root, app):
        super().__init__(root, bg="#c8eeff")
        self.app = app
        self._construir_ui()

    def _construir_ui(self):
        # Suelo en tono más brillante para celebrar la victoria
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#66bb6a", height=32).pack(side="bottom", fill="x")

        # Botón VOLVER AL MENÚ para jugar de nuevo
        frame_btn = tk.Frame(self, bg="#c8eeff")
        frame_btn.pack(side="bottom", pady=20)

        lbl_menu = tk.Label(frame_btn, text="  VOLVER AL MENÚ  ",
                            font=("Courier", 21, "bold"),
                            bg="#f9a825", fg="#1a1060",
                            padx=20, pady=12, cursor="hand2")
        lbl_menu.pack()
        lbl_menu.bind("<Button-1>", lambda e: self.app.mostrar_menu())
        lbl_menu.bind("<Enter>",    lambda e: lbl_menu.config(bg="#e65100"))
        lbl_menu.bind("<Leave>",    lambda e: lbl_menu.config(bg="#f9a825"))

        # Espacio arriba del contenido central
        tk.Frame(self, bg="#c8eeff", height=70).pack()

        # Título y elementos de celebración
        tk.Label(self, text="PANTALLA DE VICTORIA",
                 font=("Courier", 39, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack()

        # Trofeo decorativo
        tk.Label(self, text="🏆",
                 font=("Arial", 117),
                 bg="#c8eeff").pack(pady=20)

        # Puntaje final del jugador (Requisito 04)
        tk.Label(self,
                 text=f"Puntaje final: {self.app.jugador.puntaje}",
                 font=("Courier", 34, "bold"),
                 bg="#c8eeff", fg="#f9a825").pack(pady=10)

        # Mensaje de felicitación personalizado con el nombre del jugador
        tk.Label(self,
                 text=f"¡Bien hecho, {self.app.jugador.nombre}!",
                 font=("Courier", 26),
                 bg="#c8eeff", fg="#1a1060").pack()

        tk.Label(self,
                 text="¡Restauraste todas las historias de Disney!",
                 font=("Courier", 21),
                 bg="#c8eeff", fg="#1a1060").pack(pady=5)
