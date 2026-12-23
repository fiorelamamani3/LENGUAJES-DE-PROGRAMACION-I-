import tkinter as tk
from tkinter import messagebox

CONST_NUMEROS_INICIALES = "64 25 12 22 11"

# ---------------------------------------------------------------
# PALETA DE COLORES (rosa / celeste / morado)
# ---------------------------------------------------------------
CONST_FONDO        = "#f7f0fb"   # lila muy claro
CONST_TITULO       = "#6a1b9a"   # morado
CONST_BARRA_NORMAL = "#8e44ad"   # morado medio
CONST_BARRA_COMP   = "#4fc3f7"   # celeste
CONST_BARRA_INTER  = "#ec407a"   # rosa
CONST_BOTON        = "#8e44ad"   # morado
CONST_BOTON_TXT    = "white"
CONST_RESULTADO    = "#c2185b"   # rosa oscuro
CONST_FINAL        = "#7b1fa2"   # morado
CONST_TEXTO_NORMAL = "#6a1b9a"
CONST_TEXTO_ROJO   = "#ec407a"   # rosa (antes rojo)

# ---------------------------------------------------------------
# FUNCIONES DEL ALGORITMO
# ---------------------------------------------------------------
def formato(dato_arreglo):
    return "[" + ", ".join(str(dato_x) for dato_x in dato_arreglo) + "]"


def intercambiar(dato_arreglo, dato_a, dato_b):
    dato_aux = dato_arreglo[dato_a]
    dato_arreglo[dato_a] = dato_arreglo[dato_b]
    dato_arreglo[dato_b] = dato_aux


def ordenar_burbuja_con_eventos(dato_numeros):
    dato_arreglo = dato_numeros[:]
    dato_n = len(dato_arreglo)
    dato_pasos = []
    dato_eventos = []

    dato_pasos.append(("titulo", "Metodo de Ordenacion Burbuja"))
    dato_pasos.append(("normal", "Ejemplo: Numeros = " + formato(dato_arreglo)))
    dato_pasos.append(("normal", ""))
    dato_pasos.append(("rojo", "Prueba de escritorio:"))
    for dato_k in range(dato_n):
        dato_pasos.append(("normal", f"   Numeros[{dato_k}] = {dato_arreglo[dato_k]}"))

    for dato_i in range(dato_n - 1):
        dato_pasos.append(("normal", ""))
        dato_pasos.append(("rojo", f"Pasada {dato_i + 1}: (Cuando i={dato_i})  j varia 0 a {dato_n - 2 - dato_i}"))
        dato_eventos.append({"tipo": "pasada", "arreglo": dato_arreglo[:]})

        for dato_j in range(dato_n - 1 - dato_i):
            dato_comparacion = f"   j={dato_j}: {dato_arreglo[dato_j]}>{dato_arreglo[dato_j + 1]}?"
            dato_eventos.append({"tipo": "comparar", "i": dato_j, "j": dato_j + 1, "arreglo": dato_arreglo[:]})
            if dato_arreglo[dato_j] > dato_arreglo[dato_j + 1]:
                intercambiar(dato_arreglo, dato_j, dato_j + 1)
                dato_pasos.append(("normal", f"{dato_comparacion} Si, intercambio  <->  {formato(dato_arreglo)}"))
                dato_eventos.append({"tipo": "intercambio", "i": dato_j, "j": dato_j + 1, "arreglo": dato_arreglo[:]})
            else:
                dato_pasos.append(("normal", f"{dato_comparacion} No"))

        dato_pasos.append(("resultado", f"   Resultado: {formato(dato_arreglo)}"))

    dato_pasos.append(("normal", ""))
    dato_pasos.append(("final", f"Resultado final: {formato(dato_arreglo)}"))
    dato_eventos.append({"tipo": "fin", "arreglo": dato_arreglo[:]})
    return dato_arreglo, dato_pasos, dato_eventos


def leer_numeros(dato_texto):
    dato_partes = dato_texto.replace(",", " ").split()
    if len(dato_partes) < 2:
        raise ValueError("Ingresa al menos 2 numeros.")
    return [int(dato_p) for dato_p in dato_partes]


# ---------------------------------------------------------------
# INTERFAZ
# ---------------------------------------------------------------
def mostrar_pasos(dato_salida, dato_pasos):
    dato_salida.config(state="normal")
    dato_salida.delete("1.0", tk.END)
    for dato_etiqueta, dato_texto in dato_pasos:
        dato_salida.insert(tk.END, dato_texto + "\n", dato_etiqueta)
    dato_salida.config(state="disabled")


class AnimadorBarras:
    def __init__(self, dato_canvas):
        self.canvas = dato_canvas
        self.arreglo = []
        self.barras = []
        self.animando = False

    def dibujar(self, dato_arreglo, resaltar=None, intercambio=None):
        self.canvas.delete("all")
        self.arreglo = dato_arreglo[:]
        self.barras = []
        dato_ancho_total = int(self.canvas.winfo_width()) or 640
        dato_alto_total = int(self.canvas.winfo_height()) or 260
        dato_margen = 20
        if not dato_arreglo:
            return
        dato_max_val = max(dato_arreglo) or 1
        dato_n = len(dato_arreglo)
        dato_espacio = (dato_ancho_total - 2 * dato_margen) / dato_n
        dato_ancho_barra = min(dato_espacio * 0.7, 70)

        for dato_idx, dato_valor in enumerate(dato_arreglo):
            dato_alto = (dato_valor / dato_max_val) * (dato_alto_total - 60)
            dato_x0 = dato_margen + dato_idx * dato_espacio + (dato_espacio - dato_ancho_barra) / 2
            dato_x1 = dato_x0 + dato_ancho_barra
            dato_y1 = dato_alto_total - 30
            dato_y0 = dato_y1 - dato_alto

            dato_color = CONST_BARRA_NORMAL
            if resaltar and dato_idx in resaltar:
                dato_color = CONST_BARRA_COMP
            if intercambio and dato_idx in intercambio:
                dato_color = CONST_BARRA_INTER

            dato_rect = self.canvas.create_rectangle(dato_x0, dato_y0, dato_x1, dato_y1, fill=dato_color, outline="")
            dato_texto = self.canvas.create_text((dato_x0 + dato_x1) / 2, dato_y0 - 12,
                                            text=str(dato_valor),
                                            font=("Segoe UI", 10, "bold"),
                                            fill=CONST_TEXTO_NORMAL)
            self.barras.append((dato_rect, dato_texto))

    def animar_eventos(self, dato_eventos, dato_al_terminar=None):
        self.animando = True
        dato_indice = [0]

        def paso():
            if dato_indice[0] >= len(dato_eventos):
                self.animando = False
                if dato_al_terminar:
                    dato_al_terminar()
                return
            dato_ev = dato_eventos[dato_indice[0]]
            dato_indice[0] += 1

            if dato_ev["tipo"] == "comparar":
                self.dibujar(dato_ev["arreglo"], resaltar=(dato_ev["i"], dato_ev["j"]))
                dato_delay = 300
            elif dato_ev["tipo"] == "intercambio":
                self.dibujar(dato_ev["arreglo"], intercambio=(dato_ev["i"], dato_ev["j"]))
                dato_delay = 500
            elif dato_ev["tipo"] == "pasada":
                self.dibujar(dato_ev["arreglo"])
                dato_delay = 250
            else:
                self.dibujar(dato_ev["arreglo"])
                dato_delay = 300

            self.canvas.after(dato_delay, paso)

        paso()


# ---------------------------------------------------------------
# ACCIONES
# ---------------------------------------------------------------
def accion_ordenar(dato_entrada, dato_salida, dato_lbl_resultado, dato_animador):
    try:
        dato_numeros = leer_numeros(dato_entrada.get())
    except ValueError as error:
        messagebox.showerror("Dato invalido", f"Revisa los numeros ingresados.\n{error}")
        return
    if dato_animador.animando:
        return
    dato_ordenado, dato_pasos, dato_eventos = ordenar_burbuja_con_eventos(dato_numeros)
    mostrar_pasos(dato_salida, dato_pasos)
    dato_lbl_resultado.config(text="Ordenado: " + formato(dato_ordenado))
    dato_animador.dibujar(dato_numeros)
    dato_animador.animar_eventos(dato_eventos)


def accion_limpiar(dato_entrada, dato_salida, dato_lbl_resultado, dato_animador):
    dato_entrada.delete(0, tk.END)
    dato_entrada.insert(0, CONST_NUMEROS_INICIALES)
    dato_salida.config(state="normal")
    dato_salida.delete("1.0", tk.END)
    dato_salida.config(state="disabled")
    dato_lbl_resultado.config(text="")
    try:
        dato_animador.dibujar(leer_numeros(CONST_NUMEROS_INICIALES))
    except Exception:
        dato_animador.canvas.delete("all")


def crear_interfaz():
    dato_ventana = tk.Tk()
    dato_ventana.title("Metodo de Ordenacion Burbuja")
    dato_ventana.geometry("720x820")
    dato_ventana.configure(bg=CONST_FONDO)

    tk.Label(dato_ventana, text="Metodo de Ordenacion Burbuja",
             font=("Segoe UI", 18, "bold"), fg=CONST_TITULO, bg=CONST_FONDO).pack(pady=(15, 5))

    dato_marco = tk.Frame(dato_ventana, bg=CONST_FONDO)
    dato_marco.pack(pady=5)
    tk.Label(dato_marco, text="Numeros (separados por espacio):",
             font=("Segoe UI", 11), fg=CONST_TITULO, bg=CONST_FONDO).grid(row=0, column=0, padx=5)
    dato_entrada = tk.Entry(dato_marco, font=("Segoe UI", 12), width=28, justify="center",
                       fg=CONST_TITULO, highlightbackground="#ce93d8", highlightcolor=CONST_BARRA_INTER)
    dato_entrada.insert(0, CONST_NUMEROS_INICIALES)
    dato_entrada.grid(row=0, column=1, padx=5)

    dato_marco_botones = tk.Frame(dato_ventana, bg=CONST_FONDO)
    dato_marco_botones.pack(pady=8)

    dato_lbl_resultado = tk.Label(dato_ventana, text="", font=("Segoe UI", 13, "bold"),
                             fg=CONST_RESULTADO, bg=CONST_FONDO)

    # Canvas de barras
    dato_marco_barras = tk.Frame(dato_ventana, bg="white", bd=1, relief="solid")
    dato_marco_barras.pack(fill="x", padx=15, pady=(5, 10))
    dato_canvas = tk.Canvas(dato_marco_barras, bg="white", height=260, highlightthickness=0)
    dato_canvas.pack(fill="both", expand=True)
    dato_animador = AnimadorBarras(dato_canvas)

    # Cuadro de texto
    dato_marco_texto = tk.Frame(dato_ventana)
    dato_marco_texto.pack(fill="both", expand=True, padx=15, pady=5)
    dato_barra = tk.Scrollbar(dato_marco_texto)
    dato_barra.pack(side="right", fill="y")
    dato_salida = tk.Text(dato_marco_texto, font=("Consolas", 11), bg="white",
                     yscrollcommand=dato_barra.set, state="disabled", wrap="none")
    dato_salida.pack(side="left", fill="both", expand=True)
    dato_barra.config(command=dato_salida.yview)

    dato_salida.tag_config("titulo", foreground=CONST_TITULO,      font=("Consolas", 13, "bold"))
    dato_salida.tag_config("rojo",   foreground=CONST_TEXTO_ROJO,  font=("Consolas", 11, "bold"))
    dato_salida.tag_config("normal", foreground=CONST_TEXTO_NORMAL)
    dato_salida.tag_config("resultado", foreground="#4a148c", font=("Consolas", 11, "bold"))
    dato_salida.tag_config("final",  foreground=CONST_FINAL,       font=("Consolas", 12, "bold"))

    tk.Button(dato_marco_botones, text="Ordenar", font=("Segoe UI", 11, "bold"),
              bg=CONST_BOTON, fg=CONST_BOTON_TXT, activebackground=CONST_BARRA_INTER,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_ordenar(dato_entrada, dato_salida, dato_lbl_resultado, dato_animador)).pack(side="left", padx=6)
    tk.Button(dato_marco_botones, text="Limpiar", font=("Segoe UI", 11),
              bg="#ce93d8", fg=CONST_TITULO, activebackground=CONST_BARRA_COMP,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_limpiar(dato_entrada, dato_salida, dato_lbl_resultado, dato_animador)).pack(side="left", padx=6)

    dato_lbl_resultado.pack(pady=8)

    dato_ventana.update_idletasks()
    try:
        dato_animador.dibujar(leer_numeros(CONST_NUMEROS_INICIALES))
    except Exception:
        pass

    return dato_ventana


def main():
    dato_ventana = crear_interfaz()
    dato_ventana.mainloop()


if __name__ == "__main__":
    main()
