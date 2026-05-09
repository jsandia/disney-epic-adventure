# pantalla_about.py - Pantalla con la información del proyecto (Requisito 00).
# Se muestra al hacer clic en ABOUT desde el menú principal.
# Cumple el requisito de tener un botón "About" con información del proyecto.

import tkinter as tk


class PantallaAbout(tk.Frame):

    def __init__(self, root, app):
        super().__init__(root, bg="#c8eeff")
        self.app = app
        self._construir_ui()

    def _construir_ui(self):
        # Suelo decorativo al fondo de la pantalla
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")

        # Botón VOLVER — esquina inferior derecha
        frame_volver = tk.Frame(self, bg="#c8eeff")
        frame_volver.pack(side="bottom", anchor="e", padx=40, pady=15)

        lbl_volver = tk.Label(frame_volver, text="  VOLVER  ",
                              font=("Courier", 18, "bold"),
                              bg="#1a1060", fg="white",
                              padx=15, pady=8, cursor="hand2")
        lbl_volver.pack()
        lbl_volver.bind("<Button-1>", lambda e: self.app.mostrar_menu())
        lbl_volver.bind("<Enter>",    lambda e: lbl_volver.config(bg="#3a3090"))
        lbl_volver.bind("<Leave>",    lambda e: lbl_volver.config(bg="#1a1060"))

        # Espacio arriba antes del título
        tk.Frame(self, bg="#c8eeff", height=40).pack()

        # Título de la pantalla
        tk.Label(self, text="ABOUT IT",
                 font=("Courier", 68, "bold"),
                 bg="#c8eeff", fg="#e65100").pack()

        tk.Frame(self, bg="#c8eeff", height=25).pack()

        # Caja naranja con la información del proyecto
        caja = tk.Frame(self, bg="#f9a825", padx=50, pady=35)
        caja.pack(padx=180)

        # Datos del proyecto — cambiar según corresponda a tu entrega
        lineas = [
            "Juego: Disney's Epic Adventure",
            "",
            "Proyecto 1 - Introducción a la Programación",
            "Tecnológico de Costa Rica",
            "Profesor: Ellioth Ramírez",
            "I Semestre 2026",
            "",
            "Creado por: José Sandí",
            "2024099275",
        ]

        # Mostramos cada línea como un Label dentro de la caja naranja
        for linea in lineas:
            tk.Label(caja, text=linea,
                     font=("Courier", 21),
                     bg="#f9a825", fg="#1a1060").pack()
