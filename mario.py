
# CLASE BASE Personaje

class Personaje:
    def __init__(self, nombre, x=0, y=0, vidas=3):
        self.nombre = nombre
        self.posicion_x = x
        self.posicion_y = y
        self.vidas = vidas

    def mover(self, dx=0, dy=0):
        self.posicion_x += dx
        self.posicion_y += dy
        print(f"{self.nombre} se mueve a ({self.posicion_x}, {self.posicion_y}).")

    def saltar(self, altura=1):
        print(f"{self.nombre} salta {altura} unidad(es).")

    def perder_vida(self, cantidad=1):
        self.vidas -= cantidad
        if self.vidas > 0:
            print(f"{self.nombre} pierde {cantidad} vida(s). Vidas restantes: {self.vidas}")
        else:
            print(f"{self.nombre} ha perdido todas sus vidas GAME OVER.")

   

# CLASES DERIVADAS DE Personaje

class Mario(Personaje):
    def lanzar_fuego(self):
        print(f"{self.nombre} lanza una bola de fuego!")

class Luigi(Personaje):
    def usar_hongo(self):
        self.vidas += 1
        print(f"{self.nombre} usa un hongo y gana una vida. Vidas actuales: {self.vidas}")


# CLASE Base Enemigo

class Enemigo:
    def __init__(self, tipo, x=0, y=0, danio=1, vidas=1):
        self.tipo = tipo
        self.posicion_x = x
        self.posicion_y = y
        self.danio = danio
        self.vidas = vidas

    def mover(self, dx=0, dy=0):
        self.posicion_x += dx
        self.posicion_y += dy
        print(f"{self.tipo} se mueve a ({self.posicion_x}, {self.posicion_y}).")

    def atacar(self, objetivo):
        print(f"{self.tipo} ataca a {objetivo.nombre} causando {self.danio} de daño.")
        objetivo.perder_vidas(self.danio)
        



# CLASES de Enemigo

class KoopaTroopa(Enemigo):
    def usar_casco(self):
        print(f"{self.tipo} se protege con el casco.")


class Goomba(Enemigo):
    def saltar(self):
        print(f"{self.tipo} da un pequeño salto.")


# MENÚ INTERACTIVO

def menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Mover Mario")
    print("2. Mario salta")
    print("3. Mario lanza fuego")
    print("4. Luigi se mueve")
    print("5. Luigi usa hongo")
    print("6. Koopa se mueve")
    print("7. Koopa usa casco")
    print("8. Koopa ataca a Mario")
    print("9. Goomba salta")
    print("10. Goomba ataca a Luigi")
    print("11. Mostrar estado de los personajes")
    print("0. Salir")


if __name__ == "__main__":
    # Crear personajes y enemigos
    mario = Mario("Mario", x=5, y=0)
    luigi = Luigi("Luigi", x=5, y=0)
    koopa = KoopaTroopa("Koopa Troopa", x=3, danio=2)
    goomba = Goomba("Goomba", x=8, danio=1)
    
    while True:
        menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            mario.mover(1, 0)
        elif opcion == "2":
            mario.saltar(2)
        elif opcion == "3":
            mario.lanzar_fuego()
        elif opcion == "4":
            luigi.mover(-1, 0)
        elif opcion == "5":
            luigi.usar_hongo()
        elif opcion == "6":
            koopa.mover(0, 1)
        elif opcion == "7":
            koopa.usar_casco()
        elif opcion == "8":
            koopa.atacar(mario)
        elif opcion == "9":
            goomba.saltar()
        elif opcion == "10":
            goomba.atacar(luigi)
        elif opcion == "11":
            print("\n--- ESTADO ---")
            print(f"{mario.nombre}: {mario.vidas} vidas")
            print(f"{luigi.nombre}: {luigi.vidas} vidas")
        elif opcion == "0":
            print("Saliendo del juego...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")
