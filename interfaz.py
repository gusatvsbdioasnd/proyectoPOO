import os
import tkinter as tk
from juego import Juego

TAM = 80            # tamaño de cada casilla en píxeles
VELOCIDAD = 500

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imagenes")


class Interfaz:
    def __init__(self):
        self.juego = Juego()
        self.ventana = tk.Tk()
        self.ventana.title("COYEYE")
        # barra de arriba con los puntos y el tiempo
        self.marcador = tk.Label(self.ventana, font=("Arial", 16, "bold"))
        self.marcador.pack(fill="x")
        self.canvas = tk.Canvas(self.ventana, width=5 * TAM, height=7 * TAM, bg="white")
        self.canvas.pack()
        self.ventana.bind("<Key>", self.tecla)

        self.pasto = self.cargar("7_franja_pasto.png")
        self.tierra = self.cargar("8_franja_tierra.png")
        self.roca_grande = self.cargar("1_piedra_grande.png")
        self.roca_chica = self.cargar("2_piedra_mediana.png")
        self.roca_hueca = self.cargar("3_piedra_hueca.png")
        self.corriendo = self.cargar_cuadros("4_cavernicola_corriendo.png")
        self.salto = self.cargar_cuadros("5_cavernicola_salto.png")
        self.agachado = self.cargar_cuadros("6_cavernicola_agachado.png")
        self.paso = 0       # cuenta las iteraciones

    def cargar(self, nombre):
        imagen = tk.PhotoImage(file=os.path.join(CARPETA, nombre))
        return imagen.subsample(4)

    def cargar_cuadros(self, nombre):
        hoja = tk.PhotoImage(file=os.path.join(CARPETA, nombre))
        cuadros = []
        for k in range(4):
            cuadro = hoja.copy(from_coords=(k * 320, 0, (k + 1) * 320, 320), subsample=4)
            cuadros.append(cuadro)
        return cuadros

    def iniciar(self):
        self.dibujar()
        self.ventana.after(VELOCIDAD, self.ciclo)
        self.ventana.mainloop()

    def ciclo(self):
        # el juego avanza solo; se vuelve a llamar cada VELOCIDAD ms
        if not self.juego.terminado:
            self.juego.iteracion()
            self.paso += 1
            self.dibujar()
        self.ventana.after(VELOCIDAD, self.ciclo)

    def tecla(self, evento):
        t = evento.keysym.lower()
        if self.juego.terminado:
            if t == "return":
                self.juego = Juego()        # reiniciar
                self.dibujar()
            return

        if t == "a" or t == "left":
            self.juego.mover_izquierda()
        elif t == "d" or t == "right":
            self.juego.mover_derecha()
        elif t == "w" or t == "space" or t == "up":
            self.juego.jugador.saltar()
        elif t == "s" or t == "down":
            self.juego.jugador.agacharse()
        self.dibujar()

    def dibujar_fondo(self):
        alto_franja = self.tierra.height()
        # el suelo baja junto con las rocas para que se vea que avanza
        desplazamiento = (self.paso * TAM) % alto_franja
        y = desplazamiento - alto_franja
        while y < 7 * TAM:
            # pasto en todo lo ancho
            x = 0
            while x < 5 * TAM:
                self.canvas.create_image(x, y, image=self.pasto, anchor="nw")
                x += self.pasto.width()
            # tierra encima, en los 3 carriles
            for j in range(1, 4):
                self.canvas.create_image(j * TAM, y, image=self.tierra, anchor="nw")
            y += alto_franja

    def dibujar(self):
        self.canvas.delete("all")
        self.dibujar_fondo()
        matriz = self.juego.tablero.get_tablero()

        for i in range(self.juego.tablero.filas):
            for j in range(1, 4):           # solo los carriles; las orillas son pasto
                x = j * TAM + TAM // 2      # centro de la casilla
                y = i * TAM + TAM // 2
                casilla = matriz[i][j]
                if casilla == 3:
                    self.canvas.create_image(x, y, image=self.roca_grande)
                elif casilla == 4:
                    self.canvas.create_image(x, y, image=self.roca_chica)
                elif casilla == 5:
                    self.canvas.create_image(x, y, image=self.roca_hueca)

        self.dibujar_jugador()
        self.dibujar_marcador()

        if self.juego.terminado:
            self.canvas.create_rectangle(TAM / 2, 2.5 * TAM, 4.5 * TAM, 4.5 * TAM, fill="white", outline="black", width=3)
            self.canvas.create_text(5 * TAM / 2, 3 * TAM, text="¡Chocaste!", font=("Arial", 32, "bold"), fill="red")
            self.canvas.create_text(5 * TAM / 2, 3.55 * TAM, text="Puntos: " + str(self.juego.get_puntos()), font=("Arial", 18, "bold"))
            self.canvas.create_text(5 * TAM / 2, 3.9 * TAM, text="Tiempo: " + self.formato_tiempo(), font=("Arial", 18, "bold"))
            self.canvas.create_text(5 * TAM / 2, 4.25 * TAM, text="Enter para reiniciar", font=("Arial", 14))

    def formato_tiempo(self):
        # convierte los segundos a minutos:segundos, por ejemplo 01:05
        t = int(self.juego.get_tiempo())
        minutos = t // 60
        segundos = t % 60
        return f"{minutos:02d}:{segundos:02d}"

    def dibujar_marcador(self):
        # actualiza el texto de la barra de arriba
        texto = "Puntos: " + str(self.juego.get_puntos()) + "        Tiempo: " + self.formato_tiempo()
        self.marcador.config(text=texto)

    def dibujar_jugador(self):
        jugador = self.juego.jugador
        x = jugador.get_carril() * TAM + TAM // 2
        y = 5 * TAM + TAM // 2
        if self.juego.terminado:
            imagen = self.corriendo[0]
        elif jugador.Salto():
            imagen = self.salto[2]          # el cuadro más alto del salto
        elif jugador.Agacharse():
            imagen = self.agachado[2]       # el cuadro más agachado
        else:
            imagen = self.corriendo[self.paso % 4]   # va cambiando de cuadro
        self.canvas.create_image(x, y, image=imagen)
