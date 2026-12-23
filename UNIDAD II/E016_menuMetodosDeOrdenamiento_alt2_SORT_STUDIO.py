
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

CONST_FONDO = "#FFF5FA"
CONST_BLANCO = "#FFFFFF"
CONST_ROSA = "#D98CB5"
CONST_ROSA_OSCURO = "#B96794"
CONST_LILA = "#C7A9D8"
CONST_LILA_CLARO = "#F0E5F3"
CONST_TEXTO = "#754A68"
CONST_GRIS = "#A58C9D"
CONST_VERDE = "#A8C9B5"

dato_raiz = tk.Tk()
dato_raiz.title("Sort Studio | Laboratorio de Ordenamiento")
dato_raiz.geometry("1150x780")
dato_raiz.minsize(950, 680)
dato_raiz.configure(bg=CONST_FONDO)

dato_datos = []
dato_pasos = None
dato_ejecutando = False
dato_velocidad = 600
dato_after_id = None

dato_ultimo_arreglo = []
dato_ultimos_activos = ()

# =====================================================
# FUNCIONES GENERALES
# =====================================================

def formato(dato_a):
    return "[" + ", ".join(map(str, dato_a)) + "]"


def evento(dato_mensaje, dato_a, dato_activos=()):
    yield dato_mensaje, dato_a.copy(), dato_activos


def escribir(dato_mensaje):
    dato_consola.config(state="normal")
    dato_consola.insert("end", dato_mensaje + "\n")
    dato_consola.see("end")
    dato_consola.config(state="disabled")


def limpiar_consola():
    dato_consola.config(state="normal")
    dato_consola.delete("1.0", "end")
    dato_consola.config(state="disabled")


def cancelar_evento():
    global dato_after_id

    if dato_after_id is not None:
        dato_raiz.after_cancel(dato_after_id)
        dato_after_id = None


# =====================================================
# 1. METODO DE SELECCION
# =====================================================

def seleccion(dato_a):
    dato_n = len(dato_a)

    for dato_i in range(dato_n - 1):
        dato_m = dato_i

        yield from evento(
            f"\nPASADA {dato_i+1}: i = {dato_i}. "
            f"Menor inicial = {dato_a[dato_m]}",
            dato_a, (dato_m,)
        )

        for dato_j in range(dato_i + 1, dato_n):

            dato_mensaje = (
                f"j = {dato_j}: datos[{dato_j}] = {dato_a[dato_j]} "
                f"< datos[{dato_m}] = {dato_a[dato_m]}?"
            )

            if dato_a[dato_j] < dato_a[dato_m]:
                dato_m = dato_j
                dato_mensaje += f" SI. Nuevo menor = {dato_a[dato_m]}, posicion {dato_m}"
            else:
                dato_mensaje += " NO."

            yield from evento(dato_mensaje, dato_a, (dato_j, dato_m))

        if dato_m != dato_i:
            dato_a[dato_i], dato_a[dato_m] = dato_a[dato_m], dato_a[dato_i]

            yield from evento(
                f"Intercambio: datos[{dato_i}] <-> datos[{dato_m}]",
                dato_a, (dato_i, dato_m)
            )
        else:
            yield from evento(
                "El menor ya esta en su posicion. No hay intercambio.",
                dato_a, (dato_i,)
            )

        yield from evento(
            "Resultado de la pasada: " + formato(dato_a), dato_a
        )


# =====================================================
# 2. METODO BURBUJA
# =====================================================

def burbuja(dato_a):
    dato_n = len(dato_a)

    for dato_i in range(dato_n - 1):
        dato_cambio = False

        yield from evento(
            f"\nPASADA {dato_i+1}: j varia de 0 a {dato_n-2-dato_i}",
            dato_a
        )

        for dato_j in range(dato_n - 1 - dato_i):

            dato_mensaje = (
                f"j = {dato_j}: datos[{dato_j}] = {dato_a[dato_j]} "
                f"> datos[{dato_j+1}] = {dato_a[dato_j+1]}?"
            )

            if dato_a[dato_j] > dato_a[dato_j+1]:
                dato_a[dato_j], dato_a[dato_j+1] = dato_a[dato_j+1], dato_a[dato_j]
                dato_cambio = True

                dato_mensaje += (
                    " SI. Intercambio -> " + formato(dato_a)
                )
            else:
                dato_mensaje += " NO. No se intercambia."

            yield from evento(dato_mensaje, dato_a, (dato_j, dato_j+1))

        yield from evento(
            "Resultado de la pasada: " + formato(dato_a), dato_a
        )

        if not dato_cambio:
            yield from evento(
                "No hubo intercambios. El arreglo ya esta ordenado.",
                dato_a
            )
            break


# =====================================================
# 3. METODO DE INSERCION
# =====================================================

def insercion(dato_a):
    dato_n = len(dato_a)

    for dato_i in range(1, dato_n):
        dato_temp = dato_a[dato_i]
        dato_j = dato_i

        yield from evento(
            f"\nPASADA {dato_i}: temp = {dato_temp}, posicion = {dato_i}",
            dato_a, (dato_i,)
        )

        while dato_j > 0:

            dato_mensaje = (
                f"datos[{dato_j-1}] = {dato_a[dato_j-1]} > temp = {dato_temp}?"
            )

            if dato_a[dato_j-1] > dato_temp:
                dato_mensaje += f" SI. Desplaza {dato_a[dato_j-1]} a la derecha."

                dato_a[dato_j] = dato_a[dato_j-1]

                yield from evento(
                    dato_mensaje, dato_a, (dato_j-1, dato_j)
                )

                dato_j -= 1

                yield from evento(
                    "Estado actual: " + formato(dato_a), dato_a
                )

            else:
                dato_mensaje += " NO. Se detiene el desplazamiento."

                yield from evento(
                    dato_mensaje, dato_a, (dato_j-1,)
                )
                break

        dato_a[dato_j] = dato_temp

        yield from evento(
            f"Se inserta {dato_temp} en la posicion {dato_j}",
            dato_a, (dato_j,)
        )

        yield from evento(
            "Resultado: " + formato(dato_a), dato_a
        )


# =====================================================
# 4. METODO SHELL SORT
# =====================================================

def shell(dato_a):
    dato_n = len(dato_a)
    dato_gap = dato_n // 2
    dato_pasada = 1

    while dato_gap > 0:

        yield from evento(
            f"\nPASADA {dato_pasada}: INCREMENTO (GAP) = {dato_gap}",
            dato_a
        )

        for dato_i in range(dato_gap, dato_n):

            dato_temp = dato_a[dato_i]
            dato_j = dato_i

            yield from evento(
                f"\ni = {dato_i}, temp = {dato_temp}",
                dato_a, (dato_i,)
            )

            while dato_j >= dato_gap:

                dato_indice = dato_j - dato_gap

                dato_mensaje = (
                    f"datos[{dato_indice}] = {dato_a[dato_indice]} "
                    f"> temp = {dato_temp}?"
                )

                if dato_a[dato_indice] > dato_temp:

                    dato_mensaje += (
                        f" SI. Desplaza {dato_a[dato_indice]} "
                        f"a la posicion {dato_j}."
                    )

                    dato_a[dato_j] = dato_a[dato_indice]

                    yield from evento(
                        dato_mensaje, dato_a, (dato_indice, dato_j)
                    )

                    dato_j -= dato_gap

                    yield from evento(
                        "Estado actual: " + formato(dato_a), dato_a
                    )

                else:
                    dato_mensaje += " NO."
                    yield from evento(
                        dato_mensaje, dato_a, (dato_indice,)
                    )
                    break

            dato_a[dato_j] = dato_temp

            yield from evento(
                f"Se inserta {dato_temp} en la posicion {dato_j}",
                dato_a, (dato_j,)
            )

        yield from evento(
            f"Resultado de la pasada {dato_pasada}: {formato(dato_a)}",
            dato_a
        )

        dato_gap //= 2
        dato_pasada += 1


# =====================================================
# 5. METODO QUICK SORT
# =====================================================

def particion(dato_a, dato_inicio, dato_fin):

    dato_pivote = dato_a[dato_fin]
    dato_i = dato_inicio - 1

    yield from evento(
        f"\nPARTICION [{dato_inicio}...{dato_fin}]",
        dato_a
    )

    yield from evento(
        f"Pivote = datos[{dato_fin}] = {dato_pivote}",
        dato_a, (dato_fin,)
    )

    for dato_j in range(dato_inicio, dato_fin):

        dato_mensaje = (
            f"j = {dato_j}: datos[{dato_j}] = {dato_a[dato_j]} "
            f"<= pivote ({dato_pivote})?"
        )

        if dato_a[dato_j] <= dato_pivote:

            dato_i += 1

            if dato_i != dato_j:
                dato_a[dato_i], dato_a[dato_j] = dato_a[dato_j], dato_a[dato_i]
                dato_mensaje += (
                    f" SI. i = {dato_i}. Intercambio."
                )
            else:
                dato_mensaje += (
                    f" SI. i = {dato_i}. Sin intercambio."
                )

        else:
            dato_mensaje += " NO."

        yield from evento(
            dato_mensaje, dato_a, (dato_j, dato_i, dato_fin)
        )

    dato_p = dato_i + 1

    yield from evento(
        f"P = i + 1 = {dato_i} + 1 = {dato_p}",
        dato_a, (dato_p,)
    )

    dato_a[dato_p], dato_a[dato_fin] = dato_a[dato_fin], dato_a[dato_p]

    yield from evento(
        f"Intercambio final: datos[{dato_p}] <-> datos[{dato_fin}]",
        dato_a, (dato_p, dato_fin)
    )

    yield from evento(
        "Resultado de la particion: " + formato(dato_a),
        dato_a, (dato_p,)
    )

    return dato_p


def quickSort(dato_a, dato_inicio, dato_fin):

    if dato_inicio < dato_fin:

        dato_p = yield from particion(dato_a, dato_inicio, dato_fin)

        yield from evento(
            f"\nSubarreglo izquierdo: [{dato_inicio}...{dato_p-1}]",
            dato_a
        )

        yield from quickSort(dato_a, dato_inicio, dato_p - 1)

        yield from evento(
            f"\nSubarreglo derecho: [{dato_p+1}...{dato_fin}]",
            dato_a
        )

        yield from quickSort(dato_a, dato_p + 1, dato_fin)


# =====================================================
# VISUALIZACION DE BARRAS
# =====================================================

def dibujar_barras(dato_a, dato_activos=()):

    dato_lienzo.delete("all")

    if not dato_a:
        return

    dato_ancho = dato_lienzo.winfo_width()
    dato_alto = dato_lienzo.winfo_height()

    if dato_ancho < 100:
        dato_ancho = 600

    if dato_alto < 100:
        dato_alto = 250

    dato_maximo = max(abs(dato_x) for dato_x in dato_a) or 1

    dato_espacio = dato_ancho / len(dato_a)
    dato_centro = dato_alto * 0.68

    dato_margen = 30
    dato_altura_maxima = dato_alto * 0.53

    # Linea de referencia

    dato_lienzo.create_line(
        0, dato_centro, dato_ancho, dato_centro,
        fill="#E9D8E8",
        width=2
    )

    for dato_i, dato_valor in enumerate(dato_a):

        dato_x1 = dato_i * dato_espacio + 5
        dato_x2 = (dato_i + 1) * dato_espacio - 5

        dato_altura = (
            abs(dato_valor) / dato_maximo * dato_altura_maxima
        )

        if dato_valor >= 0:
            dato_y1 = dato_centro - dato_altura
            dato_y2 = dato_centro
        else:
            dato_y1 = dato_centro
            dato_y2 = dato_centro + dato_altura

        dato_color = CONST_ROSA if dato_i in dato_activos else CONST_LILA

        dato_lienzo.create_rectangle(
            dato_x1, dato_y1, dato_x2, dato_y2,
            fill=dato_color,
            outline=""
        )

        # Valor de la barra

        dato_lienzo.create_text(
            (dato_x1+dato_x2)/2,
            dato_y1 - 12 if dato_valor >= 0 else dato_y2 + 12,
            text=str(dato_valor),
            fill=CONST_TEXTO,
            font=("Arial", 10, "bold")
        )

        # Indice

        dato_lienzo.create_text(
            (dato_x1+dato_x2)/2,
            dato_alto - 15,
            text=str(dato_i),
            fill=CONST_GRIS,
            font=("Arial", 9)
        )

    dato_lienzo.create_text(
        10, 10,
        text="INDICES",
        anchor="nw",
        fill=CONST_GRIS,
        font=("Arial", 8, "bold")
    )


# =====================================================
# CONTROL DE LA ANIMACION
# =====================================================

def siguiente():

    global dato_ejecutando, dato_after_id
    global dato_ultimo_arreglo, dato_ultimos_activos

    dato_after_id = None

    if not dato_ejecutando:
        return

    try:

        dato_mensaje, dato_arreglo, dato_activos = next(dato_pasos)

        escribir(dato_mensaje)

        dato_ultimo_arreglo = dato_arreglo.copy()
        dato_ultimos_activos = dato_activos

        dibujar_barras(dato_arreglo, dato_activos)

        dato_after_id = dato_raiz.after(
            dato_velocidad,
            siguiente
        )

    except StopIteration:

        dato_ejecutando = False

        dato_ultimo_arreglo = dato_datos.copy()
        dato_ultimos_activos = ()

        escribir("\n" + "=" * 45)
        escribir("ORDENAMIENTO COMPLETADO")
        escribir("=" * 45)

        escribir(
            "Resultado final: " + formato(dato_datos)
        )

        dibujar_barras(dato_datos)

        dato_estado.config(
            text="ORDENAMIENTO FINALIZADO",
            fg=CONST_VERDE
        )


# =====================================================
# INICIAR ORDENAMIENTO
# =====================================================

def iniciar():

    global dato_datos, dato_pasos, dato_ejecutando
    global dato_ultimo_arreglo, dato_ultimos_activos

    if dato_ejecutando:
        return

    cancelar_evento()

    try:

        dato_texto = dato_entrada.get().strip()

        if not dato_texto:
            raise ValueError

        dato_valores = [
            dato_x.strip()
            for dato_x in dato_texto.split(",")
        ]

        if any(not dato_x for dato_x in dato_valores):
            raise ValueError

        dato_datos = [int(dato_x) for dato_x in dato_valores]

        if len(dato_datos) > 100:
            messagebox.showerror(
                "Limite excedido",
                "El maximo permitido es de 100 numeros."
            )
            return

    except ValueError:

        messagebox.showerror(
            "Error de entrada",
            "Ingresa numeros enteros separados por comas."
        )
        return

    limpiar_consola()

    dato_ultimo_arreglo = dato_datos.copy()
    dato_ultimos_activos = ()

    escribir("=" * 45)
    escribir("          PRUEBA DE ESCRITORIO")
    escribir("=" * 45)

    escribir("\nDATOS GENERALES:")

    escribir(
        "Cantidad de elementos: " + str(len(dato_datos))
    )

    escribir(
        "Indices: " + ", ".join(
            f"datos[{dato_i}] = {dato_x}"
            for dato_i, dato_x in enumerate(dato_datos)
        )
    )

    escribir(
        "\nArreglo inicial: " + formato(dato_datos)
    )

    dato_metodo = dato_opcion.get()

    if dato_metodo == "Seleccion":
        dato_pasos = seleccion(dato_datos)

    elif dato_metodo == "Burbuja":
        dato_pasos = burbuja(dato_datos)

    elif dato_metodo == "Insercion":
        dato_pasos = insercion(dato_datos)

    elif dato_metodo == "Shell":
        dato_pasos = shell(dato_datos)

    elif dato_metodo == "Quick Sort":
        dato_pasos = quickSort(
            dato_datos, 0, len(dato_datos) - 1
        )

    dato_ejecutando = True

    dato_estado.config(
        text="ORDENAMIENTO EN EJECUCION",
        fg=CONST_ROSA_OSCURO
    )

    siguiente()


# =====================================================
# DETENER ORDENAMIENTO
# =====================================================

def detener():

    global dato_ejecutando

    if dato_ejecutando:

        dato_ejecutando = False
        cancelar_evento()

        escribir("\nPROCESO DETENIDO.")

        dato_estado.config(
            text="PROCESO DETENIDO",
            fg=CONST_ROSA_OSCURO
        )


# =====================================================
# REINICIAR
# =====================================================

def reiniciar():

    global dato_ejecutando, dato_pasos
    global dato_datos, dato_ultimo_arreglo, dato_ultimos_activos

    dato_ejecutando = False

    cancelar_evento()

    dato_pasos = None
    dato_datos = []

    dato_ultimo_arreglo = []
    dato_ultimos_activos = ()

    limpiar_consola()

    dibujar_barras([])

    escribir(
        "Ingresa los datos y selecciona un metodo."
    )

    dato_estado.config(
        text="ESPERANDO DATOS",
        fg=CONST_GRIS
    )


# =====================================================
# VELOCIDAD
# =====================================================

def cambiar_velocidad(dato_valor):

    global dato_velocidad

    dato_velocidad = int(float(dato_valor))


# =====================================================
# INTERFAZ GRAFICA
# =====================================================

# ESTILOS

dato_estilo = ttk.Style()

dato_estilo.theme_use("clam")

dato_estilo.configure(
    "TRadiobutton",
    background=CONST_BLANCO,
    foreground=CONST_TEXTO,
    font=("Arial", 10),
    padding=5
)

dato_estilo.map(
    "TRadiobutton",
    foreground=[("selected", CONST_ROSA_OSCURO)],
    background=[("active", CONST_LILA_CLARO)]
)

# ENCABEZADO

dato_encabezado = tk.Frame(
    dato_raiz,
    bg=CONST_FONDO
)

dato_encabezado.pack(
    fill="x",
    pady=(18, 12)
)

tk.Label(
    dato_encabezado,
    text="SORT STUDIO",
    bg=CONST_FONDO,
    fg=CONST_ROSA_OSCURO,
    font=("Georgia", 27, "bold")
).pack()

tk.Label(
    dato_encabezado,
    text="Laboratorio de algoritmos de ordenamiento",
    bg=CONST_FONDO,
    fg=CONST_TEXTO,
    font=("Arial", 10)
).pack(pady=3)


# PANEL PRINCIPAL

dato_principal = tk.Frame(
    dato_raiz,
    bg=CONST_FONDO
)

dato_principal.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# =====================================================
# MENU LATERAL
# =====================================================

dato_izquierda = tk.Frame(
    dato_principal,
    bg=CONST_BLANCO,
    padx=18,
    pady=16,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

dato_izquierda.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

tk.Label(
    dato_izquierda,
    text="METODOS",
    bg=CONST_BLANCO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 12))


dato_opcion = tk.StringVar(value="Seleccion")

for dato_nombre in [
    "Seleccion",
    "Burbuja",
    "Insercion",
    "Shell",
    "Quick Sort"
]:

    ttk.Radiobutton(
        dato_izquierda,
        text=dato_nombre,
        variable=dato_opcion,
        value=dato_nombre
    ).pack(anchor="w", pady=4)


# ENTRADA DE DATOS

tk.Label(
    dato_izquierda,
    text="INGRESA TUS DATOS",
    bg=CONST_BLANCO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 10, "bold")
).pack(
    anchor="w",
    pady=(25, 7)
)

dato_entrada = tk.Entry(
    dato_izquierda,
    width=24,
    font=("Arial", 11),
    bg=CONST_FONDO,
    fg=CONST_TEXTO,
    relief="flat",
    insertbackground=CONST_ROSA_OSCURO
)

dato_entrada.pack(
    pady=5,
    ipady=8
)

dato_entrada.insert(
    0,
    "64, 25, 12, 22, 11"
)

tk.Label(
    dato_izquierda,
    text="Separados por comas",
    bg=CONST_BLANCO,
    fg=CONST_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# BOTONES

def crear_boton(dato_texto, dato_color, dato_comando, fg=CONST_BLANCO):

    return tk.Button(
        dato_izquierda,
        text=dato_texto,
        bg=dato_color,
        fg=fg,
        activebackground=dato_color,
        activeforeground=CONST_BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Arial", 9, "bold"),
        command=dato_comando,
        pady=10
    )


crear_boton(
    "INICIAR ORDENAMIENTO",
    CONST_ROSA,
    iniciar
).pack(
    fill="x",
    pady=(22, 7)
)

crear_boton(
    "DETENER",
    CONST_LILA,
    detener
).pack(
    fill="x",
    pady=5
)

crear_boton(
    "REINICIAR",
    "#E9D8E8",
    reiniciar,
    CONST_TEXTO
).pack(
    fill="x",
    pady=5
)


# CONTROL DE VELOCIDAD

tk.Label(
    dato_izquierda,
    text="VELOCIDAD DE ANIMACION",
    bg=CONST_BLANCO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 8)
)

dato_escala = ttk.Scale(
    dato_izquierda,
    from_=100,
    to=1500,
    orient="horizontal",
    command=cambiar_velocidad
)

dato_escala.set(600)

dato_escala.pack(
    fill="x",
    pady=5
)

tk.Label(
    dato_izquierda,
    text="Rapida                    Lenta",
    bg=CONST_BLANCO,
    fg=CONST_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# ESTADO

tk.Label(
    dato_izquierda,
    text="ESTADO DEL PROCESO",
    bg=CONST_BLANCO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 7)
)

dato_estado = tk.Label(
    dato_izquierda,
    text="ESPERANDO DATOS",
    bg=CONST_BLANCO,
    fg=CONST_GRIS,
    font=("Arial", 8, "bold")
)

dato_estado.pack(anchor="w")


# PANEL DERECHO

dato_derecha = tk.Frame(
    dato_principal,
    bg=CONST_FONDO
)

dato_derecha.pack(
    side="right",
    fill="both",
    expand=True
)


# VISUALIZACION

tk.Label(
    dato_derecha,
    text="VISUALIZACION EN BARRAS",
    bg=CONST_FONDO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(0, 8)
)


dato_marco_grafico = tk.Frame(
    dato_derecha,
    bg=CONST_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

dato_marco_grafico.pack(
    fill="x"
)

dato_lienzo = tk.Canvas(
    dato_marco_grafico,
    bg=CONST_BLANCO,
    height=270,
    highlightthickness=0
)

dato_lienzo.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# PRUEBA DE ESCRITORIO

tk.Label(
    dato_derecha,
    text="PRUEBA DE ESCRITORIO",
    bg=CONST_FONDO,
    fg=CONST_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(15, 8)
)


dato_marco_consola = tk.Frame(
    dato_derecha,
    bg=CONST_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

dato_marco_consola.pack(
    fill="both",
    expand=True
)

dato_consola = tk.Text(
    dato_marco_consola,
    bg=CONST_BLANCO,
    fg=CONST_TEXTO,
    font=("Consolas", 10),
    relief="flat",
    wrap="word",
    padx=12,
    pady=12,
    spacing1=3,
    spacing3=3,
    state="disabled"
)

dato_barra_scroll = ttk.Scrollbar(
    dato_marco_consola,
    orient="vertical",
    command=dato_consola.yview
)

dato_consola.configure(
    yscrollcommand=dato_barra_scroll.set
)

dato_barra_scroll.pack(
    side="right",
    fill="y"
)

dato_consola.pack(
    side="left",
    fill="both",
    expand=True
)


# REDIBUJAR AL CAMBIAR EL TAMANO DE VENTANA

def redibujar(dato_event):

    if dato_ultimo_arreglo:
        dibujar_barras(
            dato_ultimo_arreglo,
            dato_ultimos_activos
        )


dato_lienzo.bind(
    "<Configure>",
    redibujar
)


# MENSAJE INICIAL

escribir(
    "Ingresa los datos y selecciona un metodo."
)

dato_raiz.after(
    200,
    lambda: dibujar_barras([])
)

# INICIAR APLICACION

dato_raiz.mainloop()

