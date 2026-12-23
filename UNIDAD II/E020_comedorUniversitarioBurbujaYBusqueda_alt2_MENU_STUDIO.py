
import tkinter as tk
from tkinter import ttk, messagebox

CONST_FONDO = "#FFF5FA"
CONST_ROSA = "#E6A4C4"
CONST_ROSA_OSCURO = "#C8759E"
CONST_LILA = "#C9B5E8"
CONST_MORADO = "#80618F"
CONST_TEXTO = "#59445F"
CONST_BLANCO = "#FFFFFF"
CONST_VERDE = "#A6CDBB"

dato_platos_originales = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45},
    {"nombre": "Chairo", "precio": 5, "unidades": 60},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30}
]

for dato_p in dato_platos_originales:
    dato_p["ingreso"] = dato_p["precio"] * dato_p["unidades"]


def clave(dato_p):
    return (dato_p["ingreso"], dato_p["unidades"])


def burbuja(dato_datos):
    dato_lista = [dato_p.copy() for dato_p in dato_datos]
    dato_comparaciones = 0
    dato_intercambios = 0
    dato_pasadas = 0
    dato_historial = []

    dato_n = len(dato_lista)

    for dato_i in range(dato_n - 1):
        dato_bandera = False
        dato_pasadas += 1

        for dato_j in range(dato_n - 1 - dato_i):
            dato_comparaciones += 1

            if clave(dato_lista[dato_j]) < clave(dato_lista[dato_j + 1]):
                dato_lista[dato_j], dato_lista[dato_j + 1] = dato_lista[dato_j + 1], dato_lista[dato_j]
                dato_intercambios += 1
                dato_bandera = True

        dato_historial.append([dato_p["nombre"] for dato_p in dato_lista])

        if not dato_bandera:
            break

    return dato_lista, dato_comparaciones, dato_intercambios, dato_pasadas, dato_historial


dato_ranking, _, _, _, _ = burbuja(dato_platos_originales)

dato_mejor_caso = [dato_p.copy() for dato_p in dato_ranking]
dato_peor_caso = [dato_p.copy() for dato_p in reversed(dato_ranking)]

dato_escenarios = {
    "Original": dato_platos_originales,
    "Mejor caso": dato_mejor_caso,
    "Peor caso": dato_peor_caso
}

dato_raiz = tk.Tk()
dato_raiz.title("Menu Studio | Comedor Universitario")
dato_raiz.geometry("1250x850")
dato_raiz.minsize(1050, 750)
dato_raiz.configure(bg=CONST_FONDO)

dato_estilo = ttk.Style()
dato_estilo.theme_use("clam")

dato_estilo.configure(
    "Treeview",
    background=CONST_BLANCO,
    foreground=CONST_TEXTO,
    rowheight=32,
    fieldbackground=CONST_BLANCO,
    font=("Segoe UI", 10)
)

dato_estilo.configure(
    "Treeview.Heading",
    background=CONST_ROSA,
    foreground=CONST_TEXTO,
    font=("Segoe UI", 10, "bold")
)

dato_estilo.map(
    "Treeview",
    background=[("selected", CONST_LILA)],
    foreground=[("selected", CONST_TEXTO)]
)

dato_escenario_actual = "Original"
dato_datos_actuales = []
dato_resultado_actual = None

dato_encabezado = tk.Frame(dato_raiz, bg=CONST_FONDO)
dato_encabezado.pack(fill="x", padx=25, pady=(18, 10))

tk.Label(
    dato_encabezado,
    text="MENU STUDIO",
    font=("Segoe UI", 24, "bold"),
    bg=CONST_FONDO,
    fg=CONST_MORADO
).pack(anchor="w")

tk.Label(
    dato_encabezado,
    text="Sistema de analisis de ingresos del comedor universitario",
    font=("Segoe UI", 11),
    bg=CONST_FONDO,
    fg=CONST_TEXTO
).pack(anchor="w")

dato_barra = tk.Frame(dato_raiz, bg=CONST_FONDO)
dato_barra.pack(fill="x", padx=25, pady=8)

tk.Label(
    dato_barra,
    text="Seleccionar escenario:",
    bg=CONST_FONDO,
    fg=CONST_TEXTO,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=(0, 12))


def boton_estilo(dato_texto, dato_comando, dato_color=CONST_ROSA):
    return tk.Button(
        dato_barra,
        text=dato_texto,
        command=dato_comando,
        bg=dato_color,
        fg=CONST_TEXTO,
        activebackground=CONST_LILA,
        activeforeground=CONST_TEXTO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=8,
        cursor="hand2"
    )


dato_contenido = tk.Frame(dato_raiz, bg=CONST_FONDO)
dato_contenido.pack(fill="both", expand=True, padx=25, pady=10)

dato_tarjetas = tk.Frame(dato_contenido, bg=CONST_FONDO)
dato_tarjetas.pack(fill="x", pady=8)

dato_valores_tarjetas = {}

def crear_tarjeta(dato_titulo, dato_clave_tarjeta):
    dato_tarjeta = tk.Frame(
        dato_tarjetas,
        bg=CONST_BLANCO,
        highlightbackground=CONST_ROSA,
        highlightthickness=1
    )
    dato_tarjeta.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        dato_tarjeta,
        text=dato_titulo,
        bg=CONST_BLANCO,
        fg=CONST_MORADO,
        font=("Segoe UI", 10, "bold")
    ).pack(pady=(12, 4))

    dato_valor = tk.Label(
        dato_tarjeta,
        text="0",
        bg=CONST_BLANCO,
        fg=CONST_ROSA_OSCURO,
        font=("Segoe UI", 19, "bold")
    )
    dato_valor.pack(pady=(0, 12))

    dato_valores_tarjetas[dato_clave_tarjeta] = dato_valor


crear_tarjeta("INGRESO TOTAL", "total")
crear_tarjeta("PROMEDIO", "promedio")
crear_tarjeta("UNIDADES VENDIDAS", "unidades")
crear_tarjeta("PLATOS SOBRE PROMEDIO", "superiores")

dato_graficos = tk.Frame(dato_contenido, bg=CONST_FONDO)
dato_graficos.pack(fill="x", pady=12)

def crear_grafico(dato_titulo):
    dato_marco = tk.Frame(
        dato_graficos,
        bg=CONST_BLANCO,
        highlightbackground=CONST_ROSA,
        highlightthickness=1
    )
    dato_marco.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        dato_marco,
        text=dato_titulo,
        bg=CONST_BLANCO,
        fg=CONST_MORADO,
        font=("Segoe UI", 11, "bold")
    ).pack(pady=8)

    dato_canvas = tk.Canvas(
        dato_marco,
        bg=CONST_BLANCO,
        height=245,
        highlightthickness=0
    )
    dato_canvas.pack(fill="both", expand=True, padx=8, pady=5)

    return dato_canvas


dato_grafico_ingresos = crear_grafico("INGRESOS POR PLATO (S/)")
dato_grafico_unidades = crear_grafico("UNIDADES VENDIDAS")

def dibujar_barras(dato_canvas, dato_datos, dato_campo, dato_color, dato_prefijo=""):
    dato_canvas.delete("all")

    dato_ancho = dato_canvas.winfo_width()
    if dato_ancho < 100:
        dato_ancho = 520

    dato_alto = 245
    dato_maximo = max((dato_p[dato_campo] for dato_p in dato_datos), default=1)
    dato_maximo = max(dato_maximo, 1)

    for dato_i, dato_p in enumerate(dato_datos):
        dato_y = 12 + dato_i * 29

        dato_nombre = dato_p["nombre"]
        dato_valor = dato_p[dato_campo]

        dato_canvas.create_text(
            5, dato_y + 8,
            text=dato_nombre,
            anchor="w",
            fill=CONST_TEXTO,
            font=("Segoe UI", 8)
        )

        dato_inicio = 145
        dato_fin = dato_ancho - 55
        dato_longitud = (dato_valor / dato_maximo) * (dato_fin - dato_inicio)

        dato_canvas.create_rectangle(
            dato_inicio, dato_y,
            dato_fin, dato_y + 17,
            fill="#F5EAF1",
            outline=""
        )

        dato_canvas.create_rectangle(
            dato_inicio, dato_y,
            dato_inicio + dato_longitud, dato_y + 17,
            fill=dato_color,
            outline=""
        )

        dato_canvas.create_text(
            dato_ancho - 43, dato_y + 8,
            text=f"{dato_prefijo}{dato_valor}",
            anchor="w",
            fill=CONST_MORADO,
            font=("Segoe UI", 8, "bold")
        )


dato_zona_inferior = tk.Frame(dato_contenido, bg=CONST_FONDO)
dato_zona_inferior.pack(fill="both", expand=True, pady=8)

dato_marco_tabla = tk.Frame(
    dato_zona_inferior,
    bg=CONST_BLANCO,
    highlightbackground=CONST_ROSA,
    highlightthickness=1
)
dato_marco_tabla.pack(side="left", fill="both", expand=True, padx=(5, 8))

tk.Label(
    dato_marco_tabla,
    text="RANKING DE PLATOS",
    bg=CONST_BLANCO,
    fg=CONST_MORADO,
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

dato_columnas = ("puesto", "plato", "precio", "unidades", "ingreso")

dato_tabla = ttk.Treeview(
    dato_marco_tabla,
    columns=dato_columnas,
    show="headings",
    height=8
)

dato_tabla.heading("puesto", text="Puesto")
dato_tabla.heading("plato", text="Plato")
dato_tabla.heading("precio", text="Precio")
dato_tabla.heading("unidades", text="Unidades")
dato_tabla.heading("ingreso", text="Ingreso")

dato_tabla.column("puesto", width=55, anchor="center")
dato_tabla.column("plato", width=155)
dato_tabla.column("precio", width=75, anchor="center")
dato_tabla.column("unidades", width=85, anchor="center")
dato_tabla.column("ingreso", width=90, anchor="center")

dato_tabla.pack(fill="both", expand=True, padx=10, pady=5)

dato_marco_lateral = tk.Frame(
    dato_zona_inferior,
    bg=CONST_BLANCO,
    highlightbackground=CONST_ROSA,
    highlightthickness=1,
    width=350
)
dato_marco_lateral.pack(side="right", fill="both", padx=5)
dato_marco_lateral.pack_propagate(False)

tk.Label(
    dato_marco_lateral,
    text="ANALISIS DEL ALGORITMO",
    bg=CONST_BLANCO,
    fg=CONST_MORADO,
    font=("Segoe UI", 11, "bold")
).pack(pady=(12, 8))

dato_contadores = tk.Label(
    dato_marco_lateral,
    text="",
    bg=CONST_BLANCO,
    fg=CONST_TEXTO,
    justify="left",
    font=("Segoe UI", 10),
    padx=15
)
dato_contadores.pack(anchor="w", pady=5)

tk.Label(
    dato_marco_lateral,
    text="BUSQUEDA SECUENCIAL",
    bg=CONST_BLANCO,
    fg=CONST_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 5))

dato_entrada = tk.Entry(
    dato_marco_lateral,
    font=("Segoe UI", 10),
    bg=CONST_FONDO,
    fg=CONST_TEXTO,
    relief="flat"
)
dato_entrada.pack(fill="x", padx=15, ipady=7)

dato_resultado_busqueda = tk.Label(
    dato_marco_lateral,
    text="Escribe el nombre de un plato.",
    bg=CONST_BLANCO,
    fg=CONST_TEXTO,
    wraplength=300,
    justify="left",
    font=("Segoe UI", 9)
)
dato_resultado_busqueda.pack(fill="x", padx=15, pady=8)


def buscar_plato():
    dato_nombre = dato_entrada.get().strip().lower()

    if not dato_nombre:
        messagebox.showwarning("Busqueda", "Escribe un nombre.")
        return

    for dato_i, dato_p in enumerate(dato_platos_originales):
        if dato_p["nombre"].lower() == dato_nombre:
            dato_resultado_busqueda.config(
                text=f"Plato encontrado: {dato_p['nombre']}\n"
                     f"Puesto original: {dato_i + 1}\n"
                     f"Ingreso: S/ {dato_p['ingreso']}",
                fg=CONST_MORADO
            )
            return

    dato_resultado_busqueda.config(
        text="El plato no existe en la lista.",
        fg=CONST_ROSA_OSCURO
    )


tk.Button(
    dato_marco_lateral,
    text="BUSCAR PLATO",
    command=buscar_plato,
    bg=CONST_ROSA,
    fg=CONST_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)


def buscar_menor():
    dato_ordenados = burbuja(dato_platos_originales)[0]

    for dato_i, dato_p in enumerate(dato_ordenados):
        if dato_p["ingreso"] < 250:
            dato_resultado_busqueda.config(
                text=f"Primer plato con ingreso menor a S/ 250:\n"
                     f"{dato_p['nombre']}\n"
                     f"Ingreso: S/ {dato_p['ingreso']}\n"
                     f"Puesto: {dato_i + 1}",
                fg=CONST_MORADO
            )
            return


tk.Button(
    dato_marco_lateral,
    text="BUSCAR INGRESO MENOR A S/ 250",
    command=buscar_menor,
    bg=CONST_LILA,
    fg=CONST_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)

tk.Label(
    dato_marco_lateral,
    text="INTERPRETACION",
    bg=CONST_BLANCO,
    fg=CONST_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 4))

dato_interpretacion = tk.Label(
    dato_marco_lateral,
    text="",
    bg=CONST_BLANCO,
    fg=CONST_TEXTO,
    font=("Segoe UI", 9),
    justify="left",
    wraplength=315,
    padx=12
)
dato_interpretacion.pack(fill="x", pady=5)


def actualizar(dato_nombre):
    global dato_escenario_actual, dato_datos_actuales, dato_resultado_actual

    dato_escenario_actual = dato_nombre

    if dato_nombre == "Original":
        dato_datos = [dato_p.copy() for dato_p in dato_platos_originales]
    else:
        dato_datos = [dato_p.copy() for dato_p in dato_escenarios[dato_nombre]]

    dato_ordenados, dato_comp, dato_inter, dato_pasadas, dato_historial = burbuja(dato_datos)

    dato_datos_actuales = dato_ordenados
    dato_resultado_actual = (dato_comp, dato_inter, dato_pasadas)

    dato_total = sum(dato_p["ingreso"] for dato_p in dato_platos_originales)
    dato_promedio = dato_total / len(dato_platos_originales)
    dato_unidades = sum(dato_p["unidades"] for dato_p in dato_platos_originales)

    dato_superiores = sum(
        1 for dato_p in dato_platos_originales
        if dato_p["ingreso"] > dato_promedio
    )

    dato_valores_tarjetas["total"].config(text=f"S/ {dato_total}")
    dato_valores_tarjetas["promedio"].config(text=f"S/ {dato_promedio:.2f}")
    dato_valores_tarjetas["unidades"].config(text=str(dato_unidades))
    dato_valores_tarjetas["superiores"].config(text=str(dato_superiores))

    for dato_item in dato_tabla.get_children():
        dato_tabla.delete(dato_item)

    for dato_i, dato_p in enumerate(dato_ordenados):
        dato_tabla.insert(
            "",
            "end",
            values=(
                dato_i + 1,
                dato_p["nombre"],
                f"S/ {dato_p['precio']}",
                dato_p["unidades"],
                f"S/ {dato_p['ingreso']}"
            )
        )

    dibujar_barras(
        dato_grafico_ingresos,
        dato_ordenados,
        "ingreso",
        CONST_ROSA_OSCURO,
        "S/"
    )

    dibujar_barras(
        dato_grafico_unidades,
        dato_ordenados,
        "unidades",
        CONST_MORADO
    )

    dato_contadores.config(
        text=f"Escenario: {dato_nombre}\n\n"
             f"Comparaciones: {dato_comp}\n"
             f"Intercambios: {dato_inter}\n"
             f"Pasadas: {dato_pasadas}\n\n"
             f"Orden: mayor a menor\n"
             f"Criterio: ingreso y unidades"
    )

    if dato_nombre == "Original":
        dato_texto = (
            "Se necesitan intercambios para ordenar los platos. "
            "El algoritmo organiza los ingresos de mayor a menor."
        )
    elif dato_nombre == "Mejor caso":
        dato_texto = (
            "Los platos ya están ordenados. La bandera detecta "
            "que no existen cambios y detiene el algoritmo "
            "en la primera pasada."
        )
    else:
        dato_texto = (
            "Los platos están invertidos. El algoritmo necesita "
            "el máximo número de comparaciones e intercambios "
            "para recuperar el orden."
        )

    dato_interpretacion.config(text=dato_texto)

    dato_entrada.delete(0, tk.END)
    dato_resultado_busqueda.config(
        text="Escribe el nombre de un plato.",
        fg=CONST_TEXTO
    )


boton_estilo(
    "Original",
    lambda: actualizar("Original")
).pack(side="left", padx=4)

boton_estilo(
    "Mejor caso",
    lambda: actualizar("Mejor caso"),
    CONST_LILA
).pack(side="left", padx=4)

boton_estilo(
    "Peor caso",
    lambda: actualizar("Peor caso"),
    "#E9B6C9"
).pack(side="left", padx=4)

dato_pie = tk.Label(
    dato_raiz,
    text="MENU STUDIO  |  Algoritmos de ordenamiento  |  Burbuja con bandera",
    bg=CONST_FONDO,
    fg=CONST_MORADO,
    font=("Segoe UI", 9, "italic")
)
dato_pie.pack(pady=10)

actualizar("Original")

dato_raiz.after(
    200,
    lambda: actualizar(dato_escenario_actual)
)

dato_raiz.mainloop()
