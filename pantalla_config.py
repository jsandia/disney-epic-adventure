# pantalla_config.py - Pantalla de configuración inicial del jugador (Requisito 00).
# El jugador ingresa su nombre, elige su avatar y selecciona 3 personajes iniciales.
# Al hacer clic en SIGUIENTE se crea el objeto Jugador y se generan los 5 Hollows.

import tkinter as tk
from tkinter import messagebox
from jugador import Jugador, AVATARES
from imagenes import cargar_imagen, IMAGENES_AVATARES, IMAGENES_PERSONAJES


class PantallaConfig(tk.Frame):

    def __init__(self, root, app):
        super().__init__(root, bg="#c8eeff")
        self.app = app

        self.avatar_elegido   = tk.StringVar(value=AVATARES[0])  # Avatar seleccionado (por defecto el primero)
        self.vars_personajes  = []  # Lista de tuplas (BooleanVar, personaje, checkbutton) por cada personaje
        self.checkbuttons     = []  # Referencias a los checkbuttons para poder habilitarlos/deshabilitarlos
        self.fotos_avatares   = []  # Guardamos las fotos para que Python no las elimine de memoria
        self.fotos_personajes = []  # Idem para las fotos de los personajes

        self._construir_ui()

    def _construir_ui(self):
        # Suelo decorativo al fondo
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")

        # Fila de botones inferior: VOLVER a la izquierda, SIGUIENTE a la derecha
        frame_botones = tk.Frame(self, bg="#c8eeff")
        frame_botones.pack(side="bottom", fill="x", padx=40, pady=15)

        lbl_volver = tk.Label(frame_botones, text="  ◄ VOLVER  ",
                              font=("Courier", 17),
                              bg="#37474f", fg="white",
                              padx=10, pady=8, cursor="hand2")
        lbl_volver.pack(side="left")
        lbl_volver.bind("<Button-1>", lambda e: self.app.mostrar_menu())

        lbl_sig = tk.Label(frame_botones, text="  SIGUIENTE  ►  ",
                           font=("Courier", 23, "bold"),
                           bg="#2e7d32", fg="white",
                           padx=15, pady=8, cursor="hand2")
        lbl_sig.pack(side="right")
        lbl_sig.bind("<Button-1>", lambda e: self._iniciar())
        lbl_sig.bind("<Enter>",    lambda e: lbl_sig.config(bg="#1b5e20"))
        lbl_sig.bind("<Leave>",    lambda e: lbl_sig.config(bg="#2e7d32"))

        # Layout principal: columna izquierda (nombre + avatar) y derecha (personajes)
        frame_main = tk.Frame(self, bg="#c8eeff")
        frame_main.pack(fill="both", expand=True, padx=10, pady=20)

        # ------ COLUMNA IZQUIERDA: sección 1 (nombre) y sección 2 (avatar) ------
        frame_izq = tk.Frame(frame_main, bg="#c8eeff")
        frame_izq.pack(side="left", fill="y", padx=(0, 10))

        # Sección 1 — Nombre del jugador
        tk.Label(frame_izq, text="1",
                 font=("Courier", 59, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        tk.Label(frame_izq, text="Como te llamas?",
                 font=("Courier", 23, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        # Campo de texto para que el jugador escriba su nombre
        self.entry_nombre = tk.Entry(frame_izq,
                                     font=("Courier", 21), width=22,
                                     bg="white", fg="#1a1060",
                                     relief="solid", bd=2)
        self.entry_nombre.pack(anchor="w", pady=(5, 25))

        # Sección 2 — Avatar del jugador
        tk.Label(frame_izq, text="2",
                 font=("Courier", 59, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        tk.Label(frame_izq, text="Selecciona tu avatar",
                 font=("Courier", 17, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        # Creamos un radio button por cada avatar disponible
        for avatar in AVATARES:
            foto = cargar_imagen(IMAGENES_AVATARES.get(avatar), 45)
            self.fotos_avatares.append(foto)  # guardamos referencia para no perder la imagen

            kwargs = dict(text=f"  {avatar}", variable=self.avatar_elegido, value=avatar,
                          font=("Courier", 13), bg="#c8eeff", fg="#1a1060",
                          selectcolor="#c8eeff", activebackground="#c8eeff")
            if foto:
                kwargs["image"]    = foto
                kwargs["compound"] = "left"  # imagen a la izquierda del texto

            tk.Radiobutton(frame_izq, **kwargs).pack(anchor="w", pady=4)

        # ------ COLUMNA DERECHA: sección 3 (personajes) ------
        frame_der = tk.Frame(frame_main, bg="#c8eeff")
        frame_der.pack(side="left", fill="both", expand=True)

        # Sección 3 — Selección de 3 personajes iniciales
        tk.Label(frame_der, text="3",
                 font=("Courier", 59, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        tk.Label(frame_der, text="Selecciona 3 personajes iniciales",
                 font=("Courier", 21, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(anchor="w")

        # Contador que se actualiza en tiempo real
        self.label_conteo = tk.Label(frame_der, text="Elegidos: 0 / 3",
                                     font=("Courier", 17),
                                     bg="#c8eeff", fg="#c62828")
        self.label_conteo.pack(anchor="w", pady=(2, 8))

        # Grid de checkboxes en 3 columnas para que quepan los 15 personajes
        frame_checks = tk.Frame(frame_der, bg="#c8eeff")
        frame_checks.pack(anchor="w")

        for i, p in enumerate(self.app.todos_los_personajes):
            var = tk.BooleanVar()  # True si el personaje está seleccionado

            # Texto en 2 líneas: nombre arriba, stats abajo
            texto = f"  {p.nombre}\n  HP:{p.hp_max} ATK:{p.atk} DEF:{p.defensa}"

            columna = i % 3   # 3 personajes por fila (columnas 0, 1, 2)
            fila    = i // 3  # fila 0 = personajes 0-2, fila 1 = personajes 3-5, etc.

            foto = cargar_imagen(IMAGENES_PERSONAJES.get(p.nombre), 36)
            self.fotos_personajes.append(foto)

            kwargs = dict(text=texto, variable=var,
                          font=("Courier", 13), bg="#c8eeff", fg="#1a1060",
                          selectcolor="#c8eeff", activebackground="#c8eeff",
                          command=self._validar_seleccion, justify="left")
            if foto:
                kwargs["image"]    = foto
                kwargs["compound"] = "left"

            cb = tk.Checkbutton(frame_checks, **kwargs)
            cb.grid(row=fila, column=columna, sticky="w", padx=3, pady=4)

            self.vars_personajes.append((var, p, cb))
            self.checkbuttons.append(cb)

    # Se llama automáticamente cada vez que el jugador marca o desmarca un personaje
    def _validar_seleccion(self):
        elegidos = self._get_personajes_elegidos()
        self.label_conteo.config(text=f"Elegidos: {len(elegidos)} / 3")

        # Cuando ya hay 3 elegidos, bloqueamos los checkboxes NO marcados
        # para que no se pueda elegir un 4to
        for var, p, cb in self.vars_personajes:
            if len(elegidos) >= 3 and not var.get():
                cb.config(state="disabled")
            else:
                cb.config(state="normal")

    # Devuelve la lista de objetos Personaje que están actualmente marcados
    def _get_personajes_elegidos(self):
        elegidos = []
        for var, p, cb in self.vars_personajes:
            if var.get():
                elegidos.append(p)
        return elegidos

    # Se llama al presionar SIGUIENTE — valida y avanza al mapa
    def _iniciar(self):
        nombre  = self.entry_nombre.get().strip()
        elegidos = self._get_personajes_elegidos()

        # Validación: el nombre no puede estar vacío
        if nombre == "":
            messagebox.showwarning("Falta el nombre", "Por favor ingresa tu nombre.")
            return

        # Validación: deben elegirse exactamente 3 personajes
        if len(elegidos) != 3:
            messagebox.showwarning("Personajes", "Debes elegir exactamente 3 personajes.")
            return

        # Creamos el objeto Jugador con los datos ingresados
        self.app.jugador = Jugador(nombre, self.avatar_elegido.get(), elegidos)

        # Creamos los 5 Hollows con los personajes restantes (los que el jugador NO eligió)
        self.app.crear_hollows()

        # Pasamos al mapa
        self.app.mostrar_mapa()
