
import tkinter as tk
from tkinter import ttk

# PALETA DE COLORES
CONST_MORADO = "#8B5CF6"
CONST_MORADO_OSCURO = "#5B3A9E"
CONST_AZUL = "#60A5FA"
CONST_ROSA = "#F472B6"
CONST_FONDO = "#F5F0FF"
CONST_BLANCO = "#FFFFFF"
CONST_TEXTO = "#49376B"

class TorresHanoi:

    def __init__(self, dato_ventana):
        self.ventana = dato_ventana
        self.ventana.title("Torres de Hanoi")
        self.ventana.geometry("850x620")
        self.ventana.configure(bg=CONST_FONDO)
        self.ventana.resizable(False, False)

        self.discos = 3
        self.varillas = [[], [], []]
        self.movimientos = []
        self.paso = 0
        self.ejecutando = False

        self.crear_interfaz()
        self.iniciar_juego()

    def crear_interfaz(self):

        dato_titulo = tk.Label(
            self.ventana,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg=CONST_FONDO,
            fg=CONST_MORADO_OSCURO
        )
        dato_titulo.pack(pady=15)

        dato_subtitulo = tk.Label(
            self.ventana,
            text="Resuelve el desafío paso a paso",
            font=("Arial", 11),
            bg=CONST_FONDO,
            fg=CONST_TEXTO
        )
        dato_subtitulo.pack()

        # PANEL DE CONFIGURACION
        dato_panel = tk.Frame(self.ventana, bg=CONST_FONDO)
        dato_panel.pack(pady=15)

        tk.Label(
            dato_panel,
            text="Cantidad de discos:",
            bg=CONST_FONDO,
            fg=CONST_TEXTO,
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=8)

        self.selector = tk.Spinbox(
            dato_panel,
            from_=1,
            to=6,
            width=5,
            font=("Arial", 12),
            justify="center",
            command=self.iniciar_juego
        )
        self.selector.pack(side="left")

        # AREA DE DIBUJO
        self.canvas = tk.Canvas(
            self.ventana,
            width=790,
            height=330,
            bg=CONST_BLANCO,
            highlightthickness=2,
            highlightbackground="#DCCBFF"
        )
        self.canvas.pack(pady=10)

        # INFORMACION
        self.estado = tk.Label(
            self.ventana,
            text="Presiona INICIAR para comenzar",
            font=("Arial", 12, "bold"),
            bg=CONST_FONDO,
            fg=CONST_MORADO_OSCURO
        )
        self.estado.pack(pady=5)

        self.contador = tk.Label(
            self.ventana,
            text="Movimientos: 0",
            font=("Arial", 11),
            bg=CONST_FONDO,
            fg=CONST_TEXTO
        )
        self.contador.pack()

        # BOTONES
        dato_botones = tk.Frame(self.ventana, bg=CONST_FONDO)
        dato_botones.pack(pady=15)

        tk.Button(
            dato_botones,
            text="▶ INICIAR",
            bg=CONST_MORADO,
            fg=CONST_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar
        ).pack(side="left", padx=8)

        tk.Button(
            dato_botones,
            text="↻ REINICIAR",
            bg=CONST_AZUL,
            fg=CONST_BLANCO,
            font=("Arial", 11, "bold"),
            relief="flat",
            width=13,
            command=self.iniciar_juego
        ).pack(side="left", padx=8)

        tk.Label(
            self.ventana,
            text="A: Origen       B: Auxiliar       C: Destino",
            bg=CONST_FONDO,
            fg=CONST_MORADO_OSCURO,
            font=("Arial", 10, "bold")
        ).pack(pady=5)

    # PREPARAR EL JUEGO
    def iniciar_juego(self):

        if self.ejecutando:
            self.ventana.after_cancel(self.temporizador)
            self.ejecutando = False

        self.discos = int(self.selector.get())
        self.varillas = [list(range(self.discos, 0, -1)), [], []]
        self.movimientos = []
        self.paso = 0

        self.dibujar()

        self.estado.config(text="Listo para comenzar")
        self.contador.config(text="Movimientos: 0")

    # ALGORITMO RECURSIVO
    def hanoi(self, dato_n, dato_origen, dato_auxiliar, dato_destino):

        if dato_n == 1:
            self.movimientos.append((dato_origen, dato_destino))

        else:
            self.hanoi(dato_n - 1, dato_origen, dato_destino, dato_auxiliar)

            self.movimientos.append((dato_origen, dato_destino))

            self.hanoi(dato_n - 1, dato_auxiliar, dato_origen, dato_destino)

    # INICIAR LA RESOLUCION
    def iniciar(self):

        if self.ejecutando:
            return

        self.iniciar_juego()

        self.hanoi(
            self.discos,
            0,
            1,
            2
        )

        self.ejecutando = True
        self.estado.config(text="Resolviendo las torres...")
        self.animar()

    # ANIMACION DE MOVIMIENTOS
    def animar(self):

        if self.paso < len(self.movimientos):

            dato_origen, dato_destino = self.movimientos[self.paso]

            dato_disco = self.varillas[dato_origen].pop()
            self.varillas[dato_destino].append(dato_disco)

            self.paso += 1

            self.dibujar()

            self.contador.config(
                text=f"Movimientos: {self.paso} / {len(self.movimientos)}"
            )

            self.estado.config(
                text=f"Disco {dato_disco}: {chr(65+dato_origen)} → {chr(65+dato_destino)}"
            )

            self.temporizador = self.ventana.after(
                650, self.animar
            )

        else:
            self.ejecutando = False
            self.estado.config(
                text="¡Desafío completado!"
            )

    # DIBUJAR LAS TORRES Y LOS DISCOS
    def dibujar(self):

        self.canvas.delete("all")

        dato_posiciones = [150, 395, 640]
        dato_base = 275

        dato_colores = [
            CONST_MORADO,
            CONST_AZUL,
            CONST_ROSA,
            "#A78BFA",
            "#38BDF8",
            "#F9A8D4"
        ]

        # BASE Y VARILLAS
        for dato_i, dato_x in enumerate(dato_posiciones):

            self.canvas.create_line(
                dato_x - 95, dato_base,
                dato_x + 95, dato_base,
                fill=CONST_MORADO_OSCURO,
                width=5
            )

            self.canvas.create_line(
                dato_x, 65,
                dato_x, dato_base,
                fill="#C4B5FD",
                width=7
            )

            self.canvas.create_text(
                dato_x, 300,
                text=chr(65 + dato_i),
                fill=CONST_MORADO_OSCURO,
                font=("Arial", 15, "bold")
            )

        # DIBUJAR DISCOS
        for dato_i, dato_varilla in enumerate(self.varillas):

            dato_x = dato_posiciones[dato_i]

            for dato_nivel, dato_disco in enumerate(dato_varilla):

                dato_ancho = 35 + dato_disco * 22
                dato_y = dato_base - (dato_nivel + 1) * 24

                dato_color = dato_colores[(dato_disco - 1) % len(dato_colores)]

                self.canvas.create_rectangle(
                    dato_x - dato_ancho // 2,
                    dato_y - 10,
                    dato_x + dato_ancho // 2,
                    dato_y + 10,
                    fill=dato_color,
                    outline=CONST_BLANCO,
                    width=2
                )

                self.canvas.create_text(
                    dato_x, dato_y,
                    text=str(dato_disco),
                    fill=CONST_BLANCO,
                    font=("Arial", 10, "bold")
                )


# EJECUCION DEL PROGRAMA
if __name__ == "__main__":

    dato_ventana = tk.Tk()
    dato_aplicacion = TorresHanoi(dato_ventana)
    dato_ventana.mainloop()
