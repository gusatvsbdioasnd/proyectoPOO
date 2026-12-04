# proyectoPOO
proyecto de Programación orientada a objetos 

Gustavo Gabriel Marquina Tamayo

El propósito del proyecto es crear un juego al estilo de "Subway Surfers", que es un juego en el que un personaje avanza infinitamente entre 3 carriles esquivando obstáculos.
En el juego hay obstáculos que puedes saltar, agacharte o irte hacía la casilla del costado para esquivarla.
Este juego copia la esencia de ese juego pero cambiando la temática, en este caso el personaje que se mueve es un cavernícola que esquiva piedras.

¿CÓMO JUGAR? 

es necesario contar con python 3.13 o superior

[uv](https://docs.astral.sh/uv/)

descarga: 

  git clone https://github.com/gusatvsbdioasnd/proyectoPOO.git
  
  cd TU_REPOSITORIO
  
  uv sync
  
  uv run main.py
  
  `uv sync` crea el entorno virtual e instala numpy automáticamente.

CONTROLES:

Cambiar de carril: A/D o ←/→
Saltar: espacio, W o ↑ 
Agacharse: S o ↓ 

ARCHIVOS:

`main.py`: abre el juego
`juego.py`: lógica (Tablero, Jugador, Generador, Obstaculo y sus hijas, Juego)
`interfaz.py`: ventana con tkinter
`imagenes/`: sprites del juego
`diagramas/`: diagrama de clases y diagrama de flujo
