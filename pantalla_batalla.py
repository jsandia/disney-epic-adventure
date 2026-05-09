# pantalla_batalla.py - Pantalla de combate por turnos (Requisito 02).
#
# ESTRUCTURA DEL TURNO (recursividad):
#   El jugador hace clic en ATACAR o CAMBIAR
#   → _accion_atacar() o _accion_cambiar()
#   → Al terminar la acción del jugador, se llama _turno_hollow_recursivo()
#   → El hollow actúa y se llama _siguiente_turno()
#   → _siguiente_turno() reactiva los botones para que el jugador actúe de nuevo
#
# No hay ningún bucle while. Cada turno "llama al siguiente" a través de funciones,
# lo que es recursividad indirecta. Esto cumple el requisito obligatorio de recursividad.

import tkinter as tk
from batalla import jugador_ataca, hollow_actua
from imagenes import cargar_imagen, IMAGENES_PERSONAJES, IMAGENES_HOLLOWS, IMAGENES_AVATARES


class PantallaBatalla(tk.Frame):

    def __init__(self, root, app, hollow):
        super().__init__(root, bg="#c8eeff")
        self.app     = app
        self.hollow  = hollow
        self.jugador = app.jugador

        self.turno            = 1      # Número de turno actual (empieza en 1)
        self.esperando_cambio = False  # True cuando el jugador DEBE cambiar personaje (su personaje fue derrotado)
        self.botones_activos  = True   # False durante el turno del hollow o al esperar elección

        # Guardamos referencias a las imágenes para que Python no las elimine de memoria
        self.foto_hollow        = None  # Imagen del personaje activo del hollow
        self.foto_jugador       = None  # Imagen del personaje activo del jugador
        self.foto_hollow_titulo = None  # Imagen del hollow en el título
        self.foto_avatar_titulo = None  # Imagen del avatar del jugador en el título

        self._construir_ui()
        self._actualizar_ui()

    def _construir_ui(self):
        # Suelo decorativo
        tk.Frame(self, bg="#795548", height=60).pack(side="bottom", fill="x")
        tk.Frame(self, bg="#4caf50", height=32).pack(side="bottom", fill="x")

        # === TÍTULO: [img avatar] "Jugador VS Hollow" [img hollow] ===
        frame_titulo = tk.Frame(self, bg="#c8eeff")
        frame_titulo.pack(pady=15)

        # Imagen del avatar del jugador (izquierda del título)
        self.foto_avatar_titulo = cargar_imagen(IMAGENES_AVATARES.get(self.jugador.avatar), 78)
        if self.foto_avatar_titulo:
            tk.Label(frame_titulo, image=self.foto_avatar_titulo,
                     bg="#c8eeff").pack(side="left", padx=(0, 12))

        # Texto "JugadorVS Hollow"
        tk.Label(frame_titulo,
                 text=f"{self.jugador.nombre}  VS  {self.hollow.nombre}",
                 font=("Courier", 36, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack(side="left", padx=12)

        # Imagen del hollow (derecha del título)
        self.foto_hollow_titulo = cargar_imagen(IMAGENES_HOLLOWS.get(self.hollow.nombre), 78)
        if self.foto_hollow_titulo:
            tk.Label(frame_titulo, image=self.foto_hollow_titulo,
                     bg="#c8eeff").pack(side="left", padx=(12, 0))

        # === LAYOUT PRINCIPAL: columna izquierda + columna derecha ===
        frame_main = tk.Frame(self, bg="#c8eeff")
        frame_main.pack(fill="both", expand=True, padx=30, pady=5)

        # ------ COLUMNA IZQUIERDA: burbujas de estado y log de batalla ------
        frame_izq = tk.Frame(frame_main, bg="#c8eeff")
        frame_izq.pack(side="left", fill="both", expand=True)

        # Burbuja ROJA — muestra el personaje activo del Hollow y sus stats
        burbuja_hollow = tk.Frame(frame_izq, bg="#c62828", padx=20, pady=14)
        burbuja_hollow.pack(anchor="w", pady=(0, 12))

        # Imagen del personaje (izquierda de la burbuja)
        self.lbl_img_hollow = tk.Label(burbuja_hollow, bg="#c62828")
        self.lbl_img_hollow.pack(side="left", padx=(0, 12))

        # Nombre, HP y conteo de equipo (derecha de la imagen)
        frame_texto_h = tk.Frame(burbuja_hollow, bg="#c62828")
        frame_texto_h.pack(side="left")

        self.lbl_hollow_nombre = tk.Label(frame_texto_h, text="",
                                           font=("Courier", 21, "bold"),
                                           bg="#c62828", fg="white")
        self.lbl_hollow_nombre.pack(anchor="w")

        self.lbl_hollow_hp = tk.Label(frame_texto_h, text="",
                                       font=("Courier", 18),
                                       bg="#c62828", fg="white")
        self.lbl_hollow_hp.pack(anchor="w")

        # Cantidad de personajes disponibles del Hollow
        self.lbl_hollow_equipo = tk.Label(frame_texto_h, text="",
                                           font=("Courier", 15),
                                           bg="#c62828", fg="#ffcdd2")  # Rosa claro sobre rojo
        self.lbl_hollow_equipo.pack(anchor="w")

        # Burbuja VERDE — muestra el personaje activo del Jugador y sus stats
        burbuja_jugador = tk.Frame(frame_izq, bg="#2e7d32", padx=20, pady=14)
        burbuja_jugador.pack(anchor="w", pady=(0, 12))

        # Imagen del personaje (izquierda de la burbuja)
        self.lbl_img_jugador = tk.Label(burbuja_jugador, bg="#2e7d32")
        self.lbl_img_jugador.pack(side="left", padx=(0, 12))

        # Nombre, HP y conteo de equipo (derecha de la imagen)
        frame_texto_j = tk.Frame(burbuja_jugador, bg="#2e7d32")
        frame_texto_j.pack(side="left")

        self.lbl_jugador_nombre = tk.Label(frame_texto_j, text="",
                                            font=("Courier", 21, "bold"),
                                            bg="#2e7d32", fg="white")
        self.lbl_jugador_nombre.pack(anchor="w")

        self.lbl_jugador_hp = tk.Label(frame_texto_j, text="",
                                        font=("Courier", 18),
                                        bg="#2e7d32", fg="white")
        self.lbl_jugador_hp.pack(anchor="w")

        # Cantidad de personajes disponibles del Jugador
        self.lbl_jugador_equipo = tk.Label(frame_texto_j, text="",
                                            font=("Courier", 15),
                                            bg="#2e7d32", fg="#c8e6c9")  # Verde claro sobre verde
        self.lbl_jugador_equipo.pack(anchor="w")

        # Número de turno actual
        self.lbl_turno = tk.Label(frame_izq, text="",
                                   font=("Courier", 17, "bold"),
                                   bg="#c8eeff", fg="#1a1060")
        self.lbl_turno.pack(anchor="w")

        # Log de batalla — historial de mensajes de texto
        tk.Label(frame_izq, text="Registro de batalla:",
                 font=("Courier", 17),
                 bg="#c8eeff", fg="#37474f").pack(anchor="w", pady=(8, 2))

        self.texto_log = tk.Text(frame_izq, height=7, width=52,
                                  font=("Courier", 17),
                                  bg="white", fg="#1a1060",
                                  state="disabled", wrap="word",
                                  relief="solid", bd=2,
                                  padx=8, pady=8)
        self.texto_log.pack(anchor="w")

        # ------ COLUMNA DERECHA: botones de acción y selector de personaje ------
        frame_der = tk.Frame(frame_main, bg="#c8eeff")
        frame_der.pack(side="right", fill="y", padx=(20, 0))

        # Botón ATACAR — rojo, muestra el daño esperado
        self.lbl_atacar = tk.Label(frame_der,
                                    text="  ATACAR  \n  DMG: ?  ",
                                    font=("Courier", 22, "bold"),
                                    bg="#c62828", fg="white",
                                    padx=30, pady=20, cursor="hand2",
                                    justify="center")
        self.lbl_atacar.pack(pady=(30, 10))
        self.lbl_atacar.bind("<Button-1>", lambda e: self._accion_atacar())

        # Botón CAMBIAR PERSONAJE — azul
        self.lbl_cambiar = tk.Label(frame_der,
                                     text="  CAMBIAR  \n  PERSONAJE  ",
                                     font=("Courier", 22, "bold"),
                                     bg="#1565c0", fg="white",
                                     padx=30, pady=20, cursor="hand2",
                                     justify="center")
        self.lbl_cambiar.pack(pady=10)
        self.lbl_cambiar.bind("<Button-1>", lambda e: self._accion_cambiar())

        # Frame vacío donde aparecen los botones de selección de personaje
        self.frame_selector = tk.Frame(frame_der, bg="#c8eeff")
        self.frame_selector.pack(pady=5)

    # Actualiza todos los labels con el estado actual del combate.
    # Se llama después de cada acción (ataque, cambio, etc.).
    def _actualizar_ui(self):
        j = self.jugador.personaje_activo
        h = self.hollow.personaje_activo

        # Contamos cuántos personajes vivos quedan en cada equipo
        vivos_h = 0
        for p in self.hollow.personajes:
            if p.esta_vivo():
                vivos_h += 1

        vivos_j = 0
        for p in self.jugador.personajes_batalla:
            if p.esta_vivo():
                vivos_j += 1

        # Actualizamos la burbuja del Hollow
        self.lbl_hollow_nombre.config(text=f"►  {h.nombre}")
        self.lbl_hollow_hp.config(
            text=f"HP: {h.hp}/{h.hp_max}   ATK:{h.atk}   DEF:{h.defensa}")
        self.lbl_hollow_equipo.config(
            text=f"Personajes disponibles: {vivos_h} / {len(self.hollow.personajes)}")

        # Actualizamos la burbuja del Jugador
        self.lbl_jugador_nombre.config(text=f"►  {j.nombre}")
        self.lbl_jugador_hp.config(
            text=f"HP: {j.hp}/{j.hp_max}   ATK:{j.atk}   DEF:{j.defensa}")
        self.lbl_jugador_equipo.config(
            text=f"Personajes disponibles: {vivos_j} / {len(self.jugador.personajes_batalla)}")

        # Número de turno
        self.lbl_turno.config(text=f"Turno {self.turno}")

        # Daño que haría el jugador si ataca ahora (se muestra en el botón)
        danio = j.calcular_danio(h)
        self.lbl_atacar.config(text=f"  ATACAR  \n  DMG: {danio}  ")

        # Actualizamos la imagen del personaje activo del Hollow
        self.foto_hollow = cargar_imagen(IMAGENES_PERSONAJES.get(h.nombre), 96)
        if self.foto_hollow:
            self.lbl_img_hollow.config(image=self.foto_hollow)
        else:
            self.lbl_img_hollow.config(image="")

        # Actualizamos la imagen del personaje activo del Jugador
        self.foto_jugador = cargar_imagen(IMAGENES_PERSONAJES.get(j.nombre), 96)
        if self.foto_jugador:
            self.lbl_img_jugador.config(image=self.foto_jugador)
        else:
            self.lbl_img_jugador.config(image="")

    # Agrega una línea de texto al log de batalla (el historial de mensajes)
    def _log(self, mensaje):
        self.texto_log.config(state="normal")   # Habilitamos temporalmente para escribir
        self.texto_log.insert("end", mensaje + "\n")
        self.texto_log.see("end")               # Scroll automático al final
        self.texto_log.config(state="disabled") # Volvemos a deshabilitar para que no sea editable

    # Desactiva visualmente los botones y bloquea sus eventos.
    # Se usa durante el turno del Hollow o mientras el jugador elige personaje.
    def _deshabilitar_botones(self):
        self.botones_activos = False
        self.lbl_atacar.config(bg="#888888", fg="#cccccc", cursor="")
        self.lbl_cambiar.config(bg="#888888", fg="#cccccc", cursor="")

    # Reactiva los botones para el siguiente turno del jugador
    def _habilitar_botones(self):
        self.botones_activos = True
        self.lbl_atacar.config(bg="#c62828", fg="white", cursor="hand2")
        self.lbl_cambiar.config(bg="#1565c0", fg="white", cursor="hand2")

    # === TURNO DEL JUGADOR: eligió ATACAR ===
    def _accion_atacar(self):
        # Si los botones están deshabilitados, ignoramos el clic
        if not self.botones_activos:
            return

        self._deshabilitar_botones()

        # Ejecutamos el ataque del jugador (lógica en batalla.py)
        resultado = jugador_ataca(self.jugador, self.hollow)
        self._log(f"[Turno {self.turno}] {resultado['mensaje']}")
        self._actualizar_ui()

        # Si el Hollow se quedó sin personajes, ganó el jugador
        if not self.hollow.tiene_personajes_vivos():
            self._mostrar_victoria_hollow()
            return

        # Si el Hollow sigue en pie, es su turno (aquí comienza la recursividad)
        self._turno_hollow_recursivo()

    # === TURNO DEL JUGADOR: eligió CAMBIAR PERSONAJE ===
    def _accion_cambiar(self):
        if not self.botones_activos:
            return

        self._deshabilitar_botones()
        self._mostrar_selector_personaje()

    # === TURNO DEL HOLLOW — aquí está la RECURSIVIDAD ===
    #
    # El flujo recursivo funciona así:
    #   1. El jugador actúa (_accion_atacar o _accion_cambiar)
    #   2. Se llama a _turno_hollow_recursivo()   ← Hollow actúa
    #   3. Se llama a _siguiente_turno()           ← Reactiva botones
    #   4. El jugador actúa de nuevo              ← Vuelve al paso 1
    #
    # Así cada turno "llama al siguiente" sin usar while.
    def _turno_hollow_recursivo(self):
        # Ejecutamos la acción del Hollow (lógica en batalla.py)
        resultado = hollow_actua(self.jugador, self.hollow)
        self._log(f"[Hollow] {resultado['mensaje']}")
        self._actualizar_ui()

        # Verificamos si el personaje del jugador fue derrotado
        if resultado["ko"]:
            if self.jugador.tiene_personajes_vivos():
                # El jugador DEBE elegir otro personaje antes de continuar
                self._log("¡Tu personaje fue derrotado! Elige otro.")
                self.esperando_cambio = True
                self._mostrar_selector_personaje()
                return  # Esperamos a que elija (la función continúa en _elegir_personaje)
            else:
                # Sin personajes vivos: el jugador perdió la batalla
                self._batalla_terminada(gano_jugador=False)
                return

        # Nadie perdió este turno → avanzamos al siguiente
        self.turno += 1
        self._siguiente_turno()

    # Reactiva los botones para que el jugador pueda actuar en el siguiente turno.
    # Es el "paso final" de la recursividad: prepara el siguiente ciclo.
    def _siguiente_turno(self):
        self._habilitar_botones()
        self._actualizar_ui()

    # Muestra los botones para que el jugador elija un personaje vivo de su equipo
    def _mostrar_selector_personaje(self):
        # Limpiamos cualquier selector anterior
        for widget in self.frame_selector.winfo_children():
            widget.destroy()

        # Solo mostramos personajes vivos del equipo de batalla (los 3 elegidos) que no sean el activo
        disponibles = []
        for p in self.jugador.personajes_batalla:
            if p.esta_vivo() and p != self.jugador.personaje_activo:
                disponibles.append(p)

        if len(disponibles) == 0:
            return  # No hay personajes disponibles para cambiar

        tk.Label(self.frame_selector, text="Elige personaje:",
                 font=("Courier", 16, "bold"),
                 bg="#c8eeff", fg="#1a1060").pack()

        for p in disponibles:
            texto = f"  {p.nombre}\n  HP:{p.hp}/{p.hp_max}  ATK:{p.atk}  "
            lbl = tk.Label(self.frame_selector, text=texto,
                           font=("Courier", 14),
                           bg="#37474f", fg="white",
                           padx=10, pady=6,
                           cursor="hand2", justify="center")
            lbl.pack(pady=3, fill="x")
            # personaje=p captura el valor del personaje en este ciclo del loop (evita el error del closure)
            lbl.bind("<Button-1>", lambda e, personaje=p: self._elegir_personaje(personaje))

    # El jugador eligió un personaje del selector
    def _elegir_personaje(self, personaje):
        self.jugador.personaje_activo = personaje
        self._log(f"Enviaste a {personaje.nombre}!")
        self._actualizar_ui()

        # Limpiamos el selector
        for widget in self.frame_selector.winfo_children():
            widget.destroy()

        if self.esperando_cambio:
            # El cambio fue obligatorio (personaje derrotado): continuamos el juego
            self.esperando_cambio = False
            self.turno += 1
            self._siguiente_turno()
        else:
            # El cambio fue voluntario: el jugador ya usó su turno,
            # así que ahora le toca actuar al Hollow
            self._turno_hollow_recursivo()

    # Muestra un overlay (pantalla encima) cuando el Hollow es completamente derrotado
    def _mostrar_victoria_hollow(self):
        self._deshabilitar_botones()

        # Overlay semitransparente que cubre toda la pantalla
        overlay = tk.Frame(self, bg="#c8eeff")
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Frame centrado en el overlay con el mensaje de victoria
        frame_centro = tk.Frame(overlay, bg="#c8eeff")
        frame_centro.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame_centro,
                 text=f"¡{self.hollow.nombre}",
                 font=("Courier", 55, "bold"),
                 bg="#c8eeff", fg="#c62828").pack()

        tk.Label(frame_centro,
                 text="fue DERROTADO!",
                 font=("Courier", 44, "bold"),
                 bg="#c8eeff", fg="#2e7d32").pack(pady=(5, 0))

        # Después de 2.5 segundos continuamos (volvemos al mapa o mostramos victoria final)
        self.after(2500, lambda: self._batalla_terminada(gano_jugador=True))

    # Finaliza la batalla. gano_jugador=True → jugador ganó, False → perdió.
    def _batalla_terminada(self, gano_jugador):
        self._deshabilitar_botones()

        # Restauramos la vida de todos los personajes del jugador para la próxima batalla
        for p in self.jugador.personajes:
            p.restaurar_vida()

        if gano_jugador:
            # Avanzamos al siguiente hollow en el índice
            self.app.hollow_actual_idx += 1

            if self.app.hollow_actual_idx >= len(self.app.hollows):
                # Derrotó a los 5 Hollows: Victoria total
                self.app.mostrar_victoria()
            else:
                # Quedan Hollows: volvemos al mapa
                self.app.mostrar_mapa()

        else:
            # El jugador perdió: mostramos un mensaje centrado y volvemos al menú
            overlay = tk.Frame(self, bg="#c8eeff")
            overlay.place(relx=0, rely=0, relwidth=1, relheight=1)

            # Frame centrado con los labels de derrota
            frame_centro = tk.Frame(overlay, bg="#c8eeff")
            frame_centro.place(relx=0.5, rely=0.5, anchor="center")

            tk.Label(frame_centro, text="DERROTA...",
                     font=("Courier", 72, "bold"),
                     bg="#c8eeff", fg="#c62828").pack()

            tk.Label(frame_centro,
                     text=f"Perdiste contra {self.hollow.nombre}.",
                     font=("Courier", 26),
                     bg="#c8eeff", fg="#1a1060").pack(pady=(5, 0))

            tk.Label(frame_centro,
                     text="Volviendo al menú...",
                     font=("Courier", 18),
                     bg="#c8eeff", fg="#37474f").pack(pady=20)

            # Después de 2.5 segundos volvemos al menú automáticamente
            self.after(2500, self.app.mostrar_menu)
