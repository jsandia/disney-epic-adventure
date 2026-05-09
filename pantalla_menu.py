# pantalla_menu.py - Primera pantalla del juego (Requisito 00).
# Muestra el título y 3 botones: INICIAR, ABOUT y SALIR.
#
# Nota técnica: usamos tk.Label en lugar de tk.Button porque en macOS
# los Button no respetan el color de fondo. Con Label + bind() logramos
# el mismo resultado y sí se ve el color.

import tkinter as tk


class PantallaMenu(tk.Frame):

    def __init__(self, root, app):
        # Heredamos de tk.Frame con fondo celeste (color "cielo")
        super().__init__(root, bg="#c8eeff")
        self.app = app
        self._construir_ui()

    def _construir_ui(self):
        # El suelo se agrega primero con side="bottom" para que quede al fondo
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")  # Tierra café
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")  # Pasto verde

        # Espacio antes del título
        tk.Frame(self, bg="#c8eeff", height=90).pack()

        # Título del juego — fuente Courier da efecto de texto de videojuego retro
        tk.Label(self, text="DISNEY'S",
                 font=("Courier", 72, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack()

        tk.Label(self, text="EPIC ADVENTURE",
                 font=("Courier", 65, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack()

        # Espacio entre el título y los botones
        tk.Frame(self, bg="#c8eeff", height=45).pack()

        # Los 3 botones principales
        self._crear_boton("INICIAR", "#2e7d32", "#1b5e20", self.app.mostrar_config)
        tk.Frame(self, bg="#c8eeff", height=12).pack()
        self._crear_boton("ABOUT",   "#f9a825", "#e65100", self.app.mostrar_about)
        tk.Frame(self, bg="#c8eeff", height=12).pack()
        self._crear_boton("SALIR",   "#c62828", "#7f0000", self.app.root.quit)

    def _crear_boton(self, texto, color, color_hover, comando):
        # Crea un Label que funciona como botón con efecto hover (cambio de color al pasar el mouse)
        # color:       color normal
        # color_hover: color cuando el mouse está encima
        # comando:     función que se ejecuta al hacer clic
        lbl = tk.Label(self, text=texto,
                       font=("Courier", 23, "bold"),
                       bg=color, fg="white",
                       padx=100, pady=14,
                       cursor="hand2")  # cursor "mano" indica que es clickeable
        lbl.pack()

        lbl.bind("<Button-1>", lambda e: comando())          # Clic izquierdo → ejecuta el comando
        lbl.bind("<Enter>",    lambda e: lbl.config(bg=color_hover))  # Mouse encima → oscurecer
        lbl.bind("<Leave>",    lambda e: lbl.config(bg=color))        # Mouse sale → restaurar color
