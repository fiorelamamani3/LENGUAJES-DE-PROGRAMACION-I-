import tkinter as tk
from tkinter import font

class VisualizadorBurbuja(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ordenamiento Burbuja")
        self.geometry("750x620")
        self.configure(bg="#FDFBF7")  # Fondo crema suave

        # Array inicial basado en la prueba de escritorio
        self.numeros = [64, 25, 12, 22, 11]  #
        self.n = len(self.numeros)
        
        self.i = 0
        self.j = 0

        self.crear_interfaz()

    def crear_interfaz(self):
        dato_fuente_titulo = font.Font(family="Helvetica", size=14, weight="bold")
        dato_fuente_texto = font.Font(family="Helvetica", size=10)

        # Título principal
        dato_titulo = tk.Label(self, text="Metodo de Ordenamiento Burbuja", font=dato_fuente_titulo, bg="#FDFBF7", fg="#5C4B51")
        dato_titulo.pack(pady=10)

        # Canvas para representar los números mediante barras verticales
        self.canvas = tk.Canvas(self, width=500, height=240, bg="#FFFFFF", highlightthickness=1, highlightbackground="#E8DFD8")
        self.canvas.pack(pady=10)

        # Contenedor para el registro de la prueba de escritorio
        dato_frame_texto = tk.Frame(self, bg="#FDFBF7")
        dato_frame_texto.pack(pady=5, fill=tk.BOTH, expand=True, padx=20)

        self.texto_log = tk.Text(dato_frame_texto, height=10, width=80, font=dato_fuente_texto, bg="#FFFFFF", fg="#3A3A3A", relief=tk.SOLID, bd=1)
        self.texto_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        dato_scrollbar = tk.Scrollbar(dato_frame_texto, command=self.texto_log.yview)
        dato_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.texto_log.config(yscrollcommand=dato_scrollbar.set)

        # Botones de control con estilo delicado
        dato_frame_botones = tk.Frame(self, bg="#FDFBF7")
        dato_frame_botones.pack(pady=12)

        self.btn_iniciar = tk.Button(dato_frame_botones, text="Reiniciar", font=dato_fuente_texto, bg="#E8C5C8", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.reiniciar_simulacion)
        self.btn_iniciar.pack(side=tk.LEFT, padx=8)

        self.btn_siguiente = tk.Button(dato_frame_botones, text="Siguiente Paso", font=dato_fuente_texto, bg="#D8E2DC", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.paso_burbuja)
        self.btn_siguiente.pack(side=tk.LEFT, padx=8)

        self.dibujar_barras()
        self.texto_log.insert(tk.END, f"Números almacenados en un array = {self.numeros}\n\nPrueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Índices : números [0] = {self.numeros[0]}, números [1] = {self.numeros[1]}, números [2] = {self.numeros[2]}, números [3] = {self.numeros[3]}, números [4] = {self.numeros[4]}\n\n")

    def dibujar_barras(self, activo_j=-1):
        self.canvas.delete("all")
        dato_ancho_canvas = 500
        dato_alto_canvas = 240
        dato_num_barras = len(self.numeros)
        dato_ancho_barra = 45
        dato_espacio = 30
        dato_ancho_total = dato_num_barras * dato_ancho_barra + (dato_num_barras - 1) * dato_espacio
        dato_inicio_x = (dato_ancho_canvas - dato_ancho_total) / 2

        dato_max_val = max(self.numeros) if self.numeros else 100

        for dato_idx, dato_val in enumerate(self.numeros):
            dato_x0 = dato_inicio_x + dato_idx * (dato_ancho_barra + dato_espacio)
            dato_altura_barra = (dato_val / dato_max_val) * 140
            dato_y0 = dato_alto_canvas - 45 - dato_altura_barra
            dato_x1 = dato_x0 + dato_ancho_barra
            dato_y1 = dato_alto_canvas - 45

            # Color destacado en tono rosa suave si la barra está siendo comparada
            if dato_idx == activo_j or dato_idx == activo_j + 1:
                dato_color = "#B5838D"
            else:
                dato_color = "#E5989B"

            # Dibujar barra vertical
            self.canvas.create_rectangle(dato_x0, dato_y0, dato_x1, dato_y1, fill=dato_color, outline="#6D6875")
            # Valor numérico encima de la barra
            self.canvas.create_text(dato_x0 + dato_ancho_barra/2, dato_y0 - 12, text=str(dato_val), font=("Helvetica", 10, "bold"), fill="#5C4B51")
            # Índice debajo de la barra
            self.canvas.create_text(dato_x0 + dato_ancho_barra/2, dato_alto_canvas - 25, text=f"[{dato_idx}]", font=("Helvetica", 9), fill="#6D6875")

    def reiniciar_simulacion(self):
        self.numeros = [64, 25, 12, 22, 11]  #[cite: 2]
        self.i = 0
        self.j = 0
        self.texto_log.delete("1.0", tk.END)
        self.texto_log.insert(tk.END, f"Números almacenados en un array = {self.numeros}\n\nPrueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Índices : números [0] = {self.numeros[0]}, números [1] = {self.numeros[1]}, números [2] = {self.numeros[2]}, números [3] = {self.numeros[3]}, números [4] = {self.numeros[4]}\n\n")
        self.dibujar_barras()

    def paso_burbuja(self):
        if self.i >= self.n - 1:
            self.texto_log.insert(tk.END, f"\nResultado final: {self.numeros}\n")
            self.dibujar_barras()
            return

        if self.j >= self.n - 1 - self.i:
            self.texto_log.insert(tk.END, f"Resultado: {self.numeros}\n\n")
            self.i += 1
            self.j = 0
            if self.i >= self.n - 1:
                self.texto_log.insert(tk.END, f"Resultado final: {self.numeros}\n")
                self.dibujar_barras()
                return

        if self.j == 0:
            self.texto_log.insert(tk.END, f"Pasada {self.i + 1} (i = {self.i}), j varía de 0 a {self.n - 2 - self.i}:\n\n")

        dato_val1 = self.numeros[self.j]
        dato_val2 = self.numeros[self.j + 1]
        
        self.dibujar_barras(activo_j=self.j)

        if dato_val1 > dato_val2:
            self.texto_log.insert(tk.END, f"j = {self.j}: {dato_val1} > {dato_val2}? Sí. Intercambio -> ")
            self.numeros[self.j], self.numeros[self.j + 1] = self.numeros[self.j + 1], self.numeros[self.j]
            self.texto_log.insert(tk.END, f"{self.numeros}\n\n")
        else:
            self.texto_log.insert(tk.END, f"j = {self.j}: {dato_val1} > {dato_val2}? No.\n\n")

        self.j += 1
        self.texto_log.see(tk.END)
        self.dibujar_barras()

if __name__ == "__main__":
    dato_app = VisualizadorBurbuja()
    dato_app.mainloop()
