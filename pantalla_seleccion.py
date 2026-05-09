# pantalla_seleccion.py - Pantalla de selección del equipo antes de cada batalla.
# Antes de combatir, el jugador elige exactamente 3 personajes de su roster completo
# y decide cuál va primero. Siempre es 3 vs 3.
#
# Flujo: PantallaMapa → PantallaSeleccion → PantallaBatalla

import tkinter as tk
from tkinter import messagebox
from imagenes import cargar_imagen, IMAGENES_PERSONAJES


class PantallaSeleccion(tk.Frame):

    def __init__(self, root, app):
        super().__init__(root, bg="#c8eeff")
        self.app = app
        self.vars_personajes = []          # Lista de (BooleanVar, personaje, checkbutton)
        self.checkbuttons    = []          # Referencias a los checkbuttons
        self.fotos           = []          # Guardamos fotos para que no se eliminen de memoria
        self.primero_var     = tk.StringVar(value="")  # Nombre del personaje que va primero
        self.frame_primero   = None        # Sección "¿Quién va primero?" (se crea en _construir_ui)
        self._construir_ui()

    def _construir_ui(self):
        jugador = self.app.jugador
        hollow  = self.app.hollows[self.app.hollow_actual_idx]

        # Suelo decorativo al fondo
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")

        # Botón VOLVER AL MAPA — esquina inferior izquierda
        frame_volver = tk.Frame(self, bg="#c8eeff")
        frame_volver.pack(side="bottom", anchor="w", padx=40, pady=(0, 10))

        lbl_volver = tk.Label(frame_volver, text="  ◄ VOLVER AL MAPA  ",
                              font=("Courier", 17),
                              bg="#37474f", fg="white",
                              padx=10, pady=6, cursor="hand2")
        lbl_volver.pack()
        lbl_volver.bind("<Button-1>", lambda e: self.app.mostrar_mapa())

        # Botón COMBATIR — esquina inferior derecha
        frame_btn = tk.Frame(self, bg="#c8eeff")
        frame_btn.pack(side="bottom", anchor="e", padx=40, pady=10)

        lbl_btn = tk.Label(frame_btn,
                           text=f"  COMBATIR vs {hollow.nombre}  ►  ",
                           font=("Courier", 23, "bold"),
                           bg="#f9a825", fg="#1a1060",
                           padx=15, pady=8, cursor="hand2")
        lbl_btn.pack()
        lbl_btn.bind("<Button-1>", lambda e: self._iniciar())
        lbl_btn.bind("<Enter>",    lambda e: lbl_btn.config(bg="#e65100"))
        lbl_btn.bind("<Leave>",    lambda e: lbl_btn.config(bg="#f9a825"))

        # Título de la pantalla
        tk.Label(self, text="ELIGE TU EQUIPO",
                 font=("Courier", 49, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(pady=(20, 4))

        tk.Label(self,
                 text=f"Combate vs {hollow.nombre}  |  Elige exactamente 3 personajes",
                 font=("Courier", 17),
                 bg="#c8eeff", fg="#37474f").pack(pady=(0, 4))

        # Contador de personajes seleccionados (se actualiza en tiempo real)
        self.label_conteo = tk.Label(self, text="Elegidos: 0 / 3",
                                     font=("Courier", 17, "bold"),
                                     bg="#c8eeff", fg="#c62828")
        self.label_conteo.pack(pady=(0, 10))

        # Grid de checkboxes en 3 columnas con todos los personajes del jugador
        frame_checks = tk.Frame(self, bg="#c8eeff")
        frame_checks.pack(padx=40)

        POR_FILA = 3
        for i, p in enumerate(jugador.personajes):
            var     = tk.BooleanVar()
            fila    = i // POR_FILA
            columna = i % POR_FILA

            foto = cargar_imagen(IMAGENES_PERSONAJES.get(p.nombre), 55)
            self.fotos.append(foto)

            # Mostramos el HP actual (no el máximo) para que el jugador sepa en qué estado están
            texto  = f"  {p.nombre}\n  HP:{p.hp}/{p.hp_max}  ATK:{p.atk}"

            kwargs = dict(text=texto, variable=var,
                          font=("Courier", 14), bg="#c8eeff", fg="#1a1060",
                          selectcolor="#c8eeff", activebackground="#c8eeff",
                          command=self._validar_seleccion, justify="left")
            if foto:
                kwargs["image"]    = foto
                kwargs["compound"] = "left"

            cb = tk.Checkbutton(frame_checks, **kwargs)
            cb.grid(row=fila, column=columna, sticky="w", padx=16, pady=6)

            self.vars_personajes.append((var, p, cb))
            self.checkbuttons.append(cb)

        # Sección "¿Quién va primero?" — aparece dinámicamente cuando se eligen exactamente 3
        self.frame_primero = tk.Frame(self, bg="#c8eeff")
        self.frame_primero.pack(pady=(4, 0))

    # Se llama automáticamente cada vez que el jugador marca o desmarca un personaje
    def _validar_seleccion(self):
        elegidos = self._get_elegidos()
        self.label_conteo.config(text=f"Elegidos: {len(elegidos)} / 3")

        # Si ya hay 3, bloqueamos los demás para evitar seleccionar un 4to
        for var, p, cb in self.vars_personajes:
            if len(elegidos) >= 3 and not var.get():
                cb.config(state="disabled")
            else:
                cb.config(state="normal")

        # Reconstruimos la sección "¿Quién va primero?" (la borramos y creamos de nuevo)
        for widget in self.frame_primero.winfo_children():
            widget.destroy()

        # Solo la mostramos cuando hay exactamente 3 elegidos
        if len(elegidos) == 3:
            tk.Label(self.frame_primero, text="¿Quién va primero?",
                     font=("Courier", 17, "bold"),
                     bg="#c8eeff", fg="#1a1060").pack(pady=(6, 2))

            # Un radio button por cada personaje elegido
            for p in elegidos:
                tk.Radiobutton(self.frame_primero, text=f"  {p.nombre}",
                               variable=self.primero_var, value=p.nombre,
                               font=("Courier", 14),
                               bg="#c8eeff", fg="#1a1060",
                               selectcolor="#c8eeff",
                               activebackground="#c8eeff").pack(anchor="w", padx=40)

            # Si el radio no apunta a ninguno de los elegidos, seleccionamos el primero por defecto
            if self.primero_var.get() not in [p.nombre for p in elegidos]:
                self.primero_var.set(elegidos[0].nombre)

    # Devuelve la lista de objetos Personaje que están marcados actualmente
    def _get_elegidos(self):
        elegidos = []
        for var, p, cb in self.vars_personajes:
            if var.get():
                elegidos.append(p)
        return elegidos

    # Se llama al presionar COMBATIR — valida y arranca la batalla
    def _iniciar(self):
        elegidos = self._get_elegidos()

        if len(elegidos) != 3:
            messagebox.showwarning("Equipo incompleto",
                                   "Debes elegir exactamente 3 personajes.")
            return

        # Determinamos quién va primero según el radio button seleccionado
        primero = elegidos[0]  # valor por defecto: el primero de la lista
        for p in elegidos:
            if p.nombre == self.primero_var.get():
                primero = p
                break

        # Guardamos el equipo de batalla y el personaje activo inicial en el objeto Jugador
        self.app.jugador.personajes_batalla = elegidos
        self.app.jugador.personaje_activo   = primero

        # Pasamos a la pantalla de batalla
        self.app.mostrar_batalla()
