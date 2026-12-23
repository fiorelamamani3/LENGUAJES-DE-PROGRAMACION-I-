import tkinter as tk

class VisualizadorInsercion:
    def __init__(self, dato_raiz):
        self.raiz = dato_raiz
        self.raiz.title("Ordenamiento por Insercion")
        self.raiz.geometry("600x560")
        self.raiz.configure(bg="#fcf5f7")
        
        # Datos iniciales basados en tu codigo de C++
        self.arr = [64, 25, 12, 22, 11]
        self.n = len(self.arr)
        
        # Generar los pasos para la prueba de escritorio
        self.pasos = []
        self.generar_pasos()
        self.indice_paso = 0
        
        # Canvas para representar las barras verticales
        self.canvas = tk.Canvas(dato_raiz, width=520, height=200, bg="#ffffff", highlightthickness=1, highlightbackground="#e0c2cb")
        self.canvas.pack(pady=15)
        
        # Area de texto para la prueba de escritorio abajo
        self.texto_log = tk.Text(dato_raiz, height=12, width=70, bg="#ffffff", fg="#4a3b40", font=("Consolas", 9))
        self.texto_log.pack(pady=5)
        
        # Boton para avanzar en el ordenamiento
        self.boton = tk.Button(dato_raiz, text="Siguiente Paso", command=self.siguiente_paso, bg="#d87093", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=5)
        self.boton.pack(pady=10)
        
        # Mostrar el estado inicial
        self.actualizar_vista()

    def generar_pasos(self):
        dato_arr = list(self.arr)
        self.pasos.append({
            "array": list(dato_arr),
            "mensaje": f"Array inicial: {dato_arr}"
        })
        for dato_i in range(1, self.n):
            dato_key = dato_arr[dato_i]
            dato_j = dato_i - 1
            self.pasos.append({
                "array": list(dato_arr),
                "mensaje": f"Pasada {dato_i} (key = {dato_key}):"
            })
            while dato_j >= 0 and dato_arr[dato_j] > dato_key:
                self.pasos.append({
                    "array": list(dato_arr),
                    "mensaje": f"  {dato_arr[dato_j]} > {dato_key} -> Desplaza {dato_arr[dato_j]} a la derecha"
                })
                dato_arr[dato_j + 1] = dato_arr[dato_j]
                dato_j = dato_j - 1
            dato_arr[dato_j + 1] = dato_key
            self.pasos.append({
                "array": list(dato_arr),
                "mensaje": f"  Estado actual: {dato_arr}\n"
            })
        self.pasos.append({
            "array": list(dato_arr),
            "mensaje": f"Array final ordenado: {dato_arr}"
        })

    def actualizar_vista(self):
        if self.indice_paso < len(self.pasos):
            dato_paso = self.pasos[self.indice_paso]
            self.dibujar_barras(dato_paso["array"])
            self.texto_log.insert(tk.END, dato_paso["mensaje"] + "\n")
            self.texto_log.see(tk.END)
            self.indice_paso += 1
        else:
            self.boton.config(state=tk.DISABLED, text="Ordenamiento Finalizado")

    def siguiente_paso(self):
        self.actualizar_vista()

    def dibujar_barras(self, dato_arreglo_actual):
        self.canvas.delete("all")
        dato_max_val = max(self.arr)
        dato_ancho_canvas = 520
        dato_n = len(dato_arreglo_actual)
        dato_ancho_barra = dato_ancho_canvas // dato_n - 15
        
        for dato_idx, dato_val in enumerate(dato_arreglo_actual):
            dato_x0 = dato_idx * (dato_ancho_barra + 15) + 25
            dato_y0 = 180 - (dato_val / dato_max_val) * 130
            dato_x1 = dato_x0 + dato_ancho_barra
            dato_y1 = 180
            
            # Dibujar barra vertical
            self.canvas.create_rectangle(dato_x0, dato_y0, dato_x1, dato_y1, fill="#d87093", outline="#c71585")
            # Mostrar el valor numerico encima de la barra
            self.canvas.create_text(dato_x0 + dato_ancho_barra / 2, dato_y0 - 10, text=str(dato_val), font=("Arial", 10, "bold"), fill="#555555")

if __name__ == "__main__":
    dato_raiz = tk.Tk()
    dato_app = VisualizadorInsercion(dato_raiz)
    dato_raiz.mainloop()
