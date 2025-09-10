from math import e
from clases.enemigo import Enemigo
from clases.jugador import Jugador
import random


def main():
    nombre_jugador = input("Bienvenido a la aventura. Inresa tu nombre: ")
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Pulpo espacial", 40, 15),
        Enemigo("Astronauta zombie", 60, 7),
    ]

    enemigos_derrotados = []

    print("Comienza la aventura")

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue

        print(f"Te encontraste con un {enemigo_actual.nombre} enemigo en tu camino")

        while enemigo_actual.salud > 0 or jugador.salud > 0:
            accion = input("que desea hacer? (atacar/huir): ").lower()

            if accion == "atacar":
                dano_jugador = jugador.atacar()
                print(
                    f"Has atacado a {enemigo_actual.nombre} y le has causado {dano_jugador} puntos de vida"
                )
                enemigo_actual.recibir_dano(dano_jugador)

                if enemigo_actual.salud > 0:
                    dano_enemigo = enemigo_actual.atacar()
                    print(
                        f"El {enemigo_actual.nombre} te ataco y te causo {dano_enemigo} puntos de dano"
                    )
                    jugador.recibir_dano(dano_enemigo)

            elif accion == "huir":
                print("has decidido huir")
                break

        if jugador.salud <= 0:
            print("has perdido la partida")
            break

        if enemigo_actual.salud <= 0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)

        continuar = input("quieres seguir jugando (s/n)?: ").lower()

        if continuar != "s":
            print("el juego ha acabado")
            break
    
    if not enemigos:
        print("felicidades mataste a todos los enemigos")

if (
    __name__ == "__main__"
):  # nos asegura que solo podemos ejeciutar este script desde el programa principal
    main()
