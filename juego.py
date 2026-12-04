#jugador=1    vacío = 0   roca grande = 3   roca pequeña = 4  roca hueca = 5


import numpy as np
import random as rand
import time


class Jugador:
    def __init__(self):
        self.carril = 2
        self.saltando = False
        self.agachado = False

    def get_carril(self):
        return self.carril

    def Salto(self):
        return self.saltando

    def Agacharse(self):
        return self.agachado

    def mover_izquierda(self):
        if self.carril > 1:
            self.carril -= 1

    def mover_derecha(self):
        if self.carril < 3:
            self.carril += 1

    def saltar(self):
        if not self.saltando and not self.agachado:
            self.saltando = True

    def agacharse(self):
        if not self.saltando and not self.agachado:
            self.agachado = True

    def terminar_accion(self):
        self.saltando = False
        self.agachado = False

class Obstaculo:
    def se_esquiva(self, jugador):
        return False


class RocaGrande(Obstaculo):
    def se_esquiva(self, jugador):
        return False


class RocaChica(Obstaculo):
    def se_esquiva(self, jugador):
        return jugador.Salto()


class RocaHueca(Obstaculo):
    def se_esquiva(self, jugador):
        return jugador.Agacharse()


class Generador:
    def __init__(self):
        self.M_pasada = [3, 0, 3]
        self.libres = [1]

    def colocar_obstaculos(self):
        # se repite hasta que sea posible pasar
        while True:
            M_actual = [0, 0, 0]
            for i in range(3):
                r = rand.randint(1, 10)
                if self.M_pasada[i] == 0:
                    # roca hueca
                    if r == 1:
                        M_actual[i] = 5
                    # roca chica
                    elif r == 2:
                        M_actual[i] = 4
                    # roca grande
                    elif r == 3:
                        M_actual[i] = 3
                # alargar roca grande
                if self.M_pasada[i] == 3 and rand.randint(1, 4) == 1:
                    M_actual[i] = 3

            libres = self.buscar_libres(M_actual)
            if len(libres) > 0:
                break

        self.M_pasada = M_actual
        self.libres = libres
        return M_actual

    def buscar_libres(self, M_actual):
        libres = []
        for i in range(3):
            if M_actual[i] == 3:
                continue
            if i in self.libres:
                libres.append(i)
            elif (i - 1 in self.libres or i + 1 in self.libres) \
                    and self.M_pasada[i] == 0 and M_actual[i] == 0:
                libres.append(i)
        return libres


class Tablero:
    filas = 7
    columnas = 5

    def __init__(self):
        self.matriz = np.zeros((self.filas, self.columnas), dtype=int)
        # rocas laterales
        for i in range(self.filas):
            for j in range(self.columnas):
                if j == 0 or j == 1 or j == 3 or j == 4:
                    self.matriz[i][j] = 3

    def get_tablero(self):
        return self.matriz

    def get_casilla(self, fila, columna):
        return self.matriz[fila][columna]

    def iteracion(self, M_nueva):
        for i in range(self.filas - 1, 0, -1):
            for j in range(1, 4):
                self.matriz[i][j] = self.matriz[i - 1][j]
        for j in range(3):
            self.matriz[0][j + 1] = M_nueva[j]


class Juego:
    def __init__(self):
        self.tablero = Tablero()
        self.jugador = Jugador()
        self.generador = Generador()
        self.terminado = False
        self.puntos = 0
        self.inicio = time.time()    # momento en que empezó la partida
        self.tiempo_final = 0

    def hay_choque(self):
        casilla = self.tablero.get_casilla(5, self.jugador.get_carril())
        if casilla == 3:
            obstaculo = RocaGrande()
        elif casilla == 4:
            obstaculo = RocaChica()
        elif casilla == 5:
            obstaculo = RocaHueca()
        else:
            return False
        return not obstaculo.se_esquiva(self.jugador)

    def get_puntos(self):
        return self.puntos

    def get_tiempo(self):
        # segundos desde que empezó; al chocar se queda congelado
        if self.terminado:
            return self.tiempo_final
        return time.time() - self.inicio

    def terminar(self):
        self.terminado = True
        self.tiempo_final = time.time() - self.inicio

    def mover_izquierda(self):
        self.jugador.mover_izquierda()
        if self.hay_choque():
            self.terminar()

    def mover_derecha(self):
        self.jugador.mover_derecha()
        if self.hay_choque():
            self.terminar()

    def iteracion(self):
        self.tablero.iteracion(self.generador.colocar_obstaculos())
        if self.hay_choque():
            self.terminar()
        else:
            self.puntos += 10       # cada casilla recorrida da 10 puntos
        self.jugador.terminar_accion()

    def mostrar(self):
        C = self.tablero.get_tablero().copy()
        C[5][self.jugador.get_carril()] = 1
        for j in range(self.tablero.filas):
            for i in range(self.tablero.columnas):
                x = C[j][i]
                match x:
                    case 0:
                        print(' ', end='')
                    case 1:
                        print('☺', end='')
                    case 3:
                        print('█', end='')
                    case 4:
                        print('░', end='')
                    case 5:
                        print('○', end='')
            print()
        print("Puntos:", self.puntos, "  Tiempo:", int(self.get_tiempo()), "s")
        print()
