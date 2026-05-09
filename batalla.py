# batalla.py - Lógica pura de combate, sin input() ni print().
# Las funciones reciben los objetos jugador y hollow, modifican su estado
# (HP de personajes), y devuelven un diccionario con el mensaje de lo que pasó.
# La pantalla de batalla (pantalla_batalla.py) usa esos mensajes para actualizar la interfaz.


# El jugador ataca con su personaje activo al personaje activo del Hollow.
# Devuelve un diccionario con el campo "mensaje" describiendo lo que ocurrió.
def jugador_ataca(jugador, hollow):
    # Calculamos el daño usando la fórmula: ATK atacante - DEF defensor, mínimo 1
    danio = jugador.personaje_activo.calcular_danio(hollow.personaje_activo)
    hollow.personaje_activo.recibir_danio(danio)

    mensaje = f"{jugador.personaje_activo.nombre} ataca a {hollow.personaje_activo.nombre} por {danio} de daño!"

    # Revisamos si el personaje del Hollow fue derrotado (Requisito 02 punto 4)
    if not hollow.personaje_activo.esta_vivo():
        personaje_ko = hollow.personaje_activo

        # Lo quitamos del equipo del Hollow antes de restaurarle la vida
        hollow.personajes.remove(personaje_ko)

        # El jugador lo captura: le restaura la vida y gana 1 punto (Requisito 02 punto 6 y 04)
        jugador.capturar_personaje(personaje_ko)
        mensaje += f"\n¡{personaje_ko.nombre} capturado! +1 punto → {jugador.puntaje} / 15"

        # El Hollow envía automáticamente a otro personaje si todavía tiene
        if hollow.tiene_personajes_vivos():
            hollow.cambiar_personaje_auto()
            mensaje += f"\n{hollow.nombre} envía a {hollow.personaje_activo.nombre}!"

    return {"mensaje": mensaje}


# El Hollow actúa en su turno de forma completamente aleatoria (Requisito 02 punto 2).
# Puede atacar (70%) o cambiar de personaje (30%).
# Devuelve un diccionario con "mensaje" y "ko" (True si el personaje del jugador fue derrotado).
def hollow_actua(jugador, hollow):
    accion = hollow.decidir_accion()  # "atacar" o "cambiar" — resultado aleatorio

    if accion == "atacar":
        # El Hollow ataca al personaje activo del jugador
        danio = hollow.personaje_activo.calcular_danio(jugador.personaje_activo)
        jugador.personaje_activo.recibir_danio(danio)

        mensaje = f"{hollow.personaje_activo.nombre} ataca a {jugador.personaje_activo.nombre} por {danio} de daño!"

        # Verificamos si el personaje del jugador fue derrotado
        ko = not jugador.personaje_activo.esta_vivo()
        if ko:
            mensaje += f"\n¡{jugador.personaje_activo.nombre} fue derrotado!"

        return {"mensaje": mensaje, "ko": ko}

    else:
        # El Hollow cambia de personaje automáticamente (acción aleatoria)
        hollow.cambiar_personaje_auto()
        return {
            "mensaje": f"{hollow.nombre} cambia a {hollow.personaje_activo.nombre}!",
            "ko": False
        }
