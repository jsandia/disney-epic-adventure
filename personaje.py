# personaje.py - Define la clase Personaje y la función para cargar los personajes del archivo .txt.
# Cumple el Requisito 03 (personajes en archivo de texto) y el Requisito 06 (atributos HP, ATK, DEF).


# Lee personajes.txt y devuelve una lista con los 15 objetos Personaje
def cargar_personajes():
    personajes = []  # Lista vacía donde iremos guardando los personajes

    # Abrimos el archivo en modo lectura con UTF-8 para soportar tildes y ñ
    archivo = open("personajes.txt", "r", encoding="utf-8")

    for linea in archivo:
        linea = linea.strip()  # Quitamos espacios y el salto de línea al final

        # Ignoramos líneas vacías y las que empiezan con # (son comentarios en el .txt)
        if linea == "" or linea.startswith("#"):
            continue

        # Separamos la línea por comas para obtener cada dato
        # Formato esperado: NOMBRE,PELICULA,ROL,HP,ATK,DEF
        partes   = linea.split(",")
        nombre   = partes[0]
        pelicula = partes[1]
        rol      = partes[2]
        hp       = int(partes[3])   # int() convierte el texto "50" al número 50
        atk      = int(partes[4])
        defensa  = int(partes[5])

        # Creamos el objeto y lo agregamos a la lista
        nuevo = Personaje(nombre, pelicula, rol, hp, atk, defensa)
        personajes.append(nuevo)

    archivo.close()
    return personajes


# La clase Personaje representa a un personaje del juego con sus atributos de combate.
# Cumple el Requisito 06: cada personaje tiene Vida (HP), Ataque (ATK) y Defensa (DEF).
class Personaje:

    def __init__(self, nombre, pelicula, rol, hp, atk, defensa):
        self.nombre   = nombre    # Nombre del personaje (ej: "HERCULES")
        self.pelicula = pelicula  # Película de origen (ej: "Hercules")
        self.rol      = rol       # Rol en combate: "Ataque", "Defensa" o "Balanceado"
        self.hp_max   = hp        # HP máximo — se guarda para poder restaurarlo al capturarlo
        self.hp       = hp        # HP actual — baja al recibir daño, no puede ser menor a 0
        self.atk      = atk       # Puntos de ataque — qué tanto daño hace al atacar
        self.defensa  = defensa   # Puntos de defensa — cuánto daño reduce al ser atacado

    # Devuelve True si el personaje todavía tiene vida (no fue derrotado)
    def esta_vivo(self):
        return self.hp > 0

    # Resta vida al personaje cuando recibe daño
    def recibir_danio(self, danio):
        self.hp = self.hp - danio
        if self.hp < 0:
            self.hp = 0  # El HP nunca queda negativo

    # Restaura el HP al máximo — se llama cuando el jugador captura al personaje
    def restaurar_vida(self):
        self.hp = self.hp_max

    # Calcula cuánto daño hace este personaje al atacar a 'defensor'.
    # Fórmula oficial (Requisito 02): daño = ATK atacante - DEF defensor, mínimo 1.
    def calcular_danio(self, defensor):
        danio = self.atk - defensor.defensa
        if danio < 1:
            danio = 1  # El daño mínimo siempre es 1, nunca cura ni hace 0
        return danio

    # Permite usar print(personaje) para ver su estado de forma legible
    def __str__(self):
        return f"{self.nombre} | HP: {self.hp}/{self.hp_max} | ATK: {self.atk} | DEF: {self.defensa}"
