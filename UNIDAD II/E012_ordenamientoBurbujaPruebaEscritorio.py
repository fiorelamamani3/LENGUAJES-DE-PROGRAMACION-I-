import tkinter as tk
from tkinter import messagebox

# ---------- Colores ----------
CONST_COLOR_NORMAL = "#4A90D9"
CONST_COLOR_COMPARA = "#F5C518"
CONST_COLOR_INTERCAMBIO = "#E74C3C"
CONST_COLOR_ORDENADO = "#2ECC71"

# ---------- Estado global de la simulación ----------
dato_estado = {
    "pasos": [],
    "indice": -1,
    "auto": False,
    "after_id": None,
}

dato_widgets = {}


# =====================================================
#  LÓGICA: genera todos los pasos de la prueba de escritorio
# =====================================================
def arreglo_a_texto(dato_arr):
    return " ".join(str(dato_x) for dato_x in dato_arr)


def generar_pasos(dato_datos):
    """Ejecuta burbuja y guarda cada paso para poder simularlo."""
    dato_arr = list(dato_datos)
    dato_n = len(dato_arr)
    dato_pasos = []
    dato_ordenados = set()
    dato_total_intercambios = 0

    dato_pasos.append({
        "arr": dato_arr[:], "comp": (), "ordenados": set(), "color": CONST_COLOR_NORMAL,
        "texto": f"Arreglo original: {arreglo_a_texto(dato_arr)}\n",
    })

    for dato_i in range(dato_n - 1):
        dato_pasos.append({
            "arr": dato_arr[:], "comp": (), "ordenados": set(dato_ordenados),
            "color": CONST_COLOR_NORMAL,
            "texto": f"PASADA {dato_i + 1}: i = {dato_i}",
        })
        dato_hubo_intercambio = False
        dato_paso = 1

        for dato_j in range(dato_n - 1 - dato_i):
            dato_a, dato_b = dato_arr[dato_j], dato_arr[dato_j + 1]
            if dato_a > dato_b:
                dato_pasos.append({
                    "arr": dato_arr[:], "comp": (dato_j, dato_j + 1), "ordenados": set(dato_ordenados),
                    "color": CONST_COLOR_COMPARA,
                    "texto": f"  Paso {dato_paso}: j = {dato_j} -> {dato_a} > {dato_b} (verdadero) -> intercambiar",
                })
                dato_arr[dato_j], dato_arr[dato_j + 1] = dato_arr[dato_j + 1], dato_arr[dato_j]
                dato_total_intercambios += 1
                dato_hubo_intercambio = True
                dato_pasos.append({
                    "arr": dato_arr[:], "comp": (dato_j, dato_j + 1), "ordenados": set(dato_ordenados),
                    "color": CONST_COLOR_INTERCAMBIO,
                    "texto": f"          arr[{dato_j}] <-> arr[{dato_j + 1}] -> {arreglo_a_texto(dato_arr)}",
                })
            else:
                dato_pasos.append({
                    "arr": dato_arr[:], "comp": (dato_j, dato_j + 1), "ordenados": set(dato_ordenados),
                    "color": CONST_COLOR_COMPARA,
                    "texto": f"  Paso {dato_paso}: j = {dato_j} -> {dato_a} > {dato_b} (falso) -> no intercambia",
                })
            dato_paso += 1

        dato_ordenados.add(dato_n - 1 - dato_i)
        if not dato_hubo_intercambio:
            dato_ordenados = set(range(dato_n))
        dato_pasos.append({
            "arr": dato_arr[:], "comp": (), "ordenados": set(dato_ordenados),
            "color": CONST_COLOR_NORMAL,
            "texto": f"  Resultado: {arreglo_a_texto(dato_arr)}\n",
        })
        if not dato_hubo_intercambio:
            dato_pasos.append({
                "arr": dato_arr[:], "comp": (), "ordenados": set(dato_ordenados),
                "color": CONST_COLOR_NORMAL,
                "texto": "  No hubo intercambios -> el arreglo ya está ordenado\n",
            })
            break

    dato_pasos.append({
        "arr": dato_arr[:], "comp": (), "ordenados": set(range(dato_n)), "color": CONST_COLOR_NORMAL,
        "texto": f"Total de intercambios: {dato_total_intercambios}\n\n"
                 f"Arreglo ordenado: {arreglo_a_texto(dato_arr)}",
    })
    return dato_pasos


# =====================================================
#  DIBUJO: columnas verticales
# =====================================================
def dibujar_columnas(dato_arr, dato_comp, dato_ordenados, dato_color_comp):
    dato_canvas = dato_widgets["canvas"]
    dato_canvas.delete("all")
    dato_n = len(dato_arr)
    if dato_n == 0:
        return

    dato_ancho = int(dato_canvas["width"])
    dato_alto = int(dato_canvas["height"])
    dato_margen = 30
    dato_base = dato_alto - 40
    dato_max_alto = dato_alto - 100
    dato_maximo = max(dato_arr)
    dato_espacio = (dato_ancho - 2 * dato_margen) / dato_n
    dato_ancho_col = dato_espacio * 0.7

    for dato_k, dato_valor in enumerate(dato_arr):
        dato_x0 = dato_margen + dato_k * dato_espacio + (dato_espacio - dato_ancho_col) / 2
        dato_x1 = dato_x0 + dato_ancho_col
        dato_altura = (dato_valor / dato_maximo) * dato_max_alto if dato_maximo > 0 else 0
        dato_y0 = dato_base - dato_altura

        if dato_k in dato_comp:
            dato_color = dato_color_comp
        elif dato_k in dato_ordenados:
            dato_color = CONST_COLOR_ORDENADO
        else:
            dato_color = CONST_COLOR_NORMAL

        dato_canvas.create_rectangle(dato_x0, dato_y0, dato_x1, dato_base, fill=dato_color, outline="black", width=2)
        dato_canvas.create_text((dato_x0 + dato_x1) / 2, dato_y0 - 12, text=str(dato_valor),
                           font=("Arial", 14, "bold"))
        dato_canvas.create_text((dato_x0 + dato_x1) / 2, dato_base + 15, text=f"arr[{dato_k}]",
                           font=("Arial", 10))
    dato_canvas.create_line(dato_margen - 10, dato_base, dato_ancho - dato_margen + 10, dato_base, width=2)


def mostrar_paso(dato_i):
    dato_paso = dato_estado["pasos"][dato_i]
    dibujar_columnas(dato_paso["arr"], dato_paso["comp"], dato_paso["ordenados"], dato_paso["color"])

    dato_log = dato_widgets["log"]
    dato_log.config(state="normal")
    dato_log.insert("end", dato_paso["texto"] + "\n")
    dato_log.see("end")
    dato_log.config(state="disabled")

    dato_widgets["estado"].config(text=f"Paso {dato_i} de {len(dato_estado['pasos']) - 1}")


# =====================================================
#  CONTROLES
# =====================================================
def leer_datos():
    dato_texto = dato_widgets["entrada"].get().replace(",", " ").split()
    try:
        dato_datos = [int(dato_x) for dato_x in dato_texto]
    except ValueError:
        messagebox.showerror("Error", "Escribe solo números enteros separados por espacios.")
        return None
    if len(dato_datos) < 2:
        messagebox.showerror("Error", "Escribe al menos 2 números.")
        return None
    if min(dato_datos) < 0:
        messagebox.showerror("Error", "Usa números enteros positivos.")
        return None
    if len(dato_datos) > 15:
        messagebox.showerror("Error", "Máximo 15 números.")
        return None
    return dato_datos


def pausar_auto():
    if dato_estado["after_id"] is not None:
        dato_widgets["ventana"].after_cancel(dato_estado["after_id"])
        dato_estado["after_id"] = None
    dato_estado["auto"] = False
    dato_widgets["btn_auto"].config(text="Automático")


def limpiar_log():
    dato_widgets["log"].config(state="normal")
    dato_widgets["log"].delete("1.0", "end")
    dato_widgets["log"].config(state="disabled")


def iniciar():
    """Lee los datos, genera los pasos y muestra el estado inicial."""
    pausar_auto()
    dato_datos = leer_datos()
    if dato_datos is None:
        return
    dato_estado["pasos"] = generar_pasos(dato_datos)
    dato_estado["indice"] = 0
    limpiar_log()
    mostrar_paso(0)


def siguiente():
    if not dato_estado["pasos"]:
        iniciar()
        return
    if dato_estado["indice"] < len(dato_estado["pasos"]) - 1:
        dato_estado["indice"] += 1
        mostrar_paso(dato_estado["indice"])
    else:
        pausar_auto()


def ciclo_auto():
    if not dato_estado["auto"]:
        return
    if dato_estado["indice"] >= len(dato_estado["pasos"]) - 1:
        pausar_auto()
        return
    siguiente()
    dato_retraso = dato_widgets["velocidad"].get()
    dato_estado["after_id"] = dato_widgets["ventana"].after(dato_retraso, ciclo_auto)


def alternar_auto():
    if dato_estado["auto"]:
        pausar_auto()
        return
    if not dato_estado["pasos"]:
        iniciar()
        if not dato_estado["pasos"]:
            return
    dato_estado["auto"] = True
    dato_widgets["btn_auto"].config(text="Pausar")
    ciclo_auto()


# =====================================================
#  INTERFAZ
# =====================================================
def crear_interfaz():
    dato_ventana = tk.Tk()
    dato_ventana.title("Ordenación Burbuja - Prueba de escritorio")
    dato_widgets["ventana"] = dato_ventana

    # Barra superior
    dato_barra = tk.Frame(dato_ventana)
    dato_barra.pack(pady=8)

    tk.Label(dato_barra, text="Datos:").pack(side="left")
    dato_entrada = tk.Entry(dato_barra, width=30)
    dato_entrada.insert(0, "64 25 12 22 11")
    dato_entrada.pack(side="left", padx=5)
    dato_widgets["entrada"] = dato_entrada

    tk.Button(dato_barra, text="Iniciar / Reiniciar", command=iniciar).pack(side="left", padx=3)
    tk.Button(dato_barra, text="Siguiente paso", command=siguiente).pack(side="left", padx=3)
    dato_btn_auto = tk.Button(dato_barra, text="Automático", command=alternar_auto)
    dato_btn_auto.pack(side="left", padx=3)
    dato_widgets["btn_auto"] = dato_btn_auto

    # Velocidad
    dato_vel = tk.Frame(dato_ventana)
    dato_vel.pack()
    tk.Label(dato_vel, text="Pausa entre pasos (ms):").pack(side="left")
    dato_velocidad = tk.Scale(dato_vel, from_=100, to=2000, orient="horizontal", length=200)
    dato_velocidad.set(800)
    dato_velocidad.pack(side="left")
    dato_widgets["velocidad"] = dato_velocidad

    # Leyenda
    dato_leyenda = tk.Frame(dato_ventana)
    dato_leyenda.pack(pady=4)
    for dato_texto, dato_color in [("Normal", CONST_COLOR_NORMAL), ("Comparando", CONST_COLOR_COMPARA),
                         ("Intercambio", CONST_COLOR_INTERCAMBIO), ("Ordenado", CONST_COLOR_ORDENADO)]:
        tk.Label(dato_leyenda, width=2, bg=dato_color).pack(side="left", padx=(10, 2))
        tk.Label(dato_leyenda, text=dato_texto).pack(side="left")

    # Canvas con columnas verticales
    dato_canvas = tk.Canvas(dato_ventana, width=700, height=360, bg="white",
                       highlightthickness=1, highlightbackground="gray")
    dato_canvas.pack(padx=10, pady=5)
    dato_widgets["canvas"] = dato_canvas

    dato_widgets["estado"] = tk.Label(dato_ventana, text="Pulsa 'Iniciar / Reiniciar'",
                                 font=("Arial", 11, "bold"))
    dato_widgets["estado"].pack()

    # Registro de la prueba de escritorio
    dato_marco_log = tk.Frame(dato_ventana)
    dato_marco_log.pack(padx=10, pady=8, fill="both", expand=True)
    dato_scroll = tk.Scrollbar(dato_marco_log)
    dato_scroll.pack(side="right", fill="y")
    dato_log = tk.Text(dato_marco_log, height=12, font=("Courier New", 10),
                  yscrollcommand=dato_scroll.set, state="disabled")
    dato_log.pack(side="left", fill="both", expand=True)
    dato_scroll.config(command=dato_log.yview)
    dato_widgets["log"] = dato_log

    return dato_ventana


def main():
    dato_ventana = crear_interfaz()
    iniciar()
    dato_ventana.mainloop()


if __name__ == "__main__":
    main()
