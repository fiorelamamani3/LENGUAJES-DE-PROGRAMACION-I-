"""
Visualizador de algoritmos de ordenamiento (tkinter)
- Seleccion, Burbuja, Insercion, Insercion con incremento (Shell) y Quick Sort
- Barras animadas + prueba de escritorio en tabla
- Panel con el codigo C++ del metodo: la linea que se ejecuta se ilumina
- Tonos morados y azules
"""
import random
import re
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------------------------
# Paleta (morados y azules)
# ----------------------------------------------------------------------
CONST_BG = "#120e2b"          # fondo general
CONST_PANEL = "#1d1744"       # paneles
CONST_PANEL2 = "#2a2060"      # paneles claros
CONST_TXT = "#e8e0ff"         # texto
CONST_MUTED = "#a99ee0"       # texto secundario
CONST_BTN_PURPLE = "#7b2cbf"
CONST_BTN_PURPLE_H = "#9d4edd"
CONST_BTN_BLUE = "#3a5ce5"
CONST_BTN_BLUE_H = "#5b7bff"

CONST_COLORES = {
    "normal": "#4361ee",   # azul
    "cmp": "#a06cd5",      # morado (se compara)
    "swap": "#d8b4fe",     # lila (se mueve / intercambia)
    "pivot": "#5a189a",    # morado oscuro (pivote / menor actual)
    "key": "#90e0ef",      # celeste (clave / posicion actual)
    "sorted": "#48bfe3",   # azul claro (ya ordenado)
}
CONST_LEYENDA = [
    ("normal", "Sin procesar"),
    ("cmp", "Comparando"),
    ("swap", "Intercambio / desplazo"),
    ("pivot", "Pivote / menor"),
    ("key", "Clave / posicion"),
    ("sorted", "Ordenado"),
]


# ----------------------------------------------------------------------
# Codigo C++ que se muestra en el panel (la linea resaltada sigue la ejecucion)
# ----------------------------------------------------------------------
CONST_CODIGO = {
    "Seleccion": """void seleccion(int d[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int menor = i;
        for (int j = i + 1; j < n; j++) {
            if (d[j] < d[menor])
                menor = j;
        }
        if (menor != i)
            swap(d[i], d[menor]);
    }
}""",
    "Burbuja": """void burbuja(int d[], int n) {
    for (int p = 1; p < n; p++) {
        bool hubo = false;
        for (int j = 0; j < n - p; j++) {
            if (d[j] > d[j + 1]) {
                swap(d[j], d[j + 1]);
                hubo = true;
            }
        }
        if (!hubo) break;
    }
}""",
    "Insercion": """void insercion(int d[], int n) {
    for (int i = 1; i < n; i++) {
        int clave = d[i];
        int j = i - 1;
        while (j >= 0 && d[j] > clave) {
            d[j + 1] = d[j];
            j--;
        }
        d[j + 1] = clave;
    }
}""",
    "Insercion con incremento": """void shell(int d[], int n) {
    for (int inc = n / 2; inc > 0; inc /= 2) {
        for (int i = inc; i < n; i++) {
            int clave = d[i];
            int j = i;
            while (j >= inc && d[j - inc] > clave) {
                d[j] = d[j - inc];
                j -= inc;
            }
            d[j] = clave;
        }
    }
}""",
    "Quick Sort": """void quickSort(int d[], int ini, int fin) {
    if (ini < fin) {
        int p = particion(d, ini, fin);
        quickSort(d, ini, p - 1);
        quickSort(d, p + 1, fin);
    }
}

int particion(int d[], int ini, int fin) {
    int pivote = d[fin];
    int i = ini - 1;
    for (int j = ini; j < fin; j++) {
        if (d[j] <= pivote) {
            i++;
            swap(d[i], d[j]);
        }
    }
    swap(d[i + 1], d[fin]);
    return i + 1;
}""",
}
CONST_CODIGO = {dato_k: dato_v.split("\n") for dato_k, dato_v in CONST_CODIGO.items()}


# ----------------------------------------------------------------------
# Algoritmos como generadores.
# Cada paso hace: yield (copia_del_arreglo, marcas, fila_de_tabla, linea_cpp)
#   marcas: {indice: rol}   fila: (referencia, comparacion, accion) o None
#   linea_cpp: indice (desde 0) de la linea de CODIGO que se esta ejecutando
# ----------------------------------------------------------------------
def mk(dato_done, *dato_pares):
    dato_m = {dato_k: "sorted" for dato_k in dato_done}
    for dato_idx, dato_rol in dato_pares:
        dato_m[dato_idx] = dato_rol
    return dato_m


def seleccion(dato_a):
    dato_n = len(dato_a)
    yield list(dato_a), {}, None, 0
    dato_done = set()
    for dato_i in range(dato_n - 1):
        dato_ref = f"Pasada {dato_i + 1}"
        dato_m = dato_i
        yield list(dato_a), mk(dato_done, (dato_i, "key")), None, 1
        yield list(dato_a), mk(dato_done, (dato_i, "key")), None, 2
        yield list(dato_a), mk(dato_done, (dato_i, "key")), None, 3
        for dato_j in range(dato_i + 1, dato_n):
            dato_si = dato_a[dato_j] < dato_a[dato_m]
            yield (list(dato_a), mk(dato_done, (dato_i, "key"), (dato_m, "pivot"), (dato_j, "cmp")),
                   (dato_ref, f"{dato_a[dato_j]} < {dato_a[dato_m]}", f"Si: menor en pos {dato_j}" if dato_si else "No"), 4)
            if dato_si:
                dato_m = dato_j
                yield list(dato_a), mk(dato_done, (dato_i, "key"), (dato_m, "pivot")), None, 5
        if dato_m != dato_i:
            yield list(dato_a), mk(dato_done, (dato_i, "key"), (dato_m, "pivot")), None, 7
            dato_a[dato_i], dato_a[dato_m] = dato_a[dato_m], dato_a[dato_i]
            yield (list(dato_a), mk(dato_done, (dato_i, "swap"), (dato_m, "swap")),
                   (dato_ref, "-", f"Intercambio [{dato_i}] <-> [{dato_m}]"), 8)
        else:
            yield list(dato_a), mk(dato_done, (dato_i, "key")), (dato_ref, "-", "Sin intercambio"), 7
        dato_done.add(dato_i)


def burbuja(dato_a):
    dato_n = len(dato_a)
    yield list(dato_a), {}, None, 0
    dato_done = set()
    for dato_p in range(1, dato_n):
        dato_ref = f"Pasada {dato_p}"
        dato_hubo = False
        yield list(dato_a), mk(dato_done), None, 1
        yield list(dato_a), mk(dato_done), None, 2
        yield list(dato_a), mk(dato_done), None, 3
        for dato_j in range(dato_n - dato_p):
            dato_c = f"{dato_a[dato_j]} > {dato_a[dato_j + 1]}"
            if dato_a[dato_j] > dato_a[dato_j + 1]:
                yield list(dato_a), mk(dato_done, (dato_j, "cmp"), (dato_j + 1, "cmp")), None, 4
                dato_a[dato_j], dato_a[dato_j + 1] = dato_a[dato_j + 1], dato_a[dato_j]
                yield (list(dato_a), mk(dato_done, (dato_j, "swap"), (dato_j + 1, "swap")),
                       (dato_ref, dato_c, f"Si: intercambio [{dato_j}] <-> [{dato_j + 1}]"), 5)
                dato_hubo = True
                yield list(dato_a), mk(dato_done, (dato_j, "swap"), (dato_j + 1, "swap")), None, 6
            else:
                yield (list(dato_a), mk(dato_done, (dato_j, "cmp"), (dato_j + 1, "cmp")),
                       (dato_ref, dato_c, "No cambia"), 4)
        dato_done.add(dato_n - dato_p)
        yield list(dato_a), mk(dato_done), None, 9
        if not dato_hubo:
            break


def insercion(dato_a):
    dato_n = len(dato_a)
    yield list(dato_a), {}, None, 0
    dato_done = {0}
    for dato_i in range(1, dato_n):
        dato_ref = f"Pasada {dato_i}"
        dato_clave = dato_a[dato_i]
        dato_j = dato_i - 1
        yield list(dato_a), mk(dato_done, (dato_i, "key")), None, 1
        yield (list(dato_a), mk(dato_done, (dato_i, "key")),
               (dato_ref, f"clave = {dato_clave}", "Tomo la clave"), 2)
        yield list(dato_a), mk(dato_done, (dato_i, "key")), None, 3
        dato_cortado = False
        while dato_j >= 0:
            dato_c = f"{dato_a[dato_j]} > {dato_clave}"
            if dato_a[dato_j] > dato_clave:
                yield list(dato_a), mk(dato_done, (dato_j, "cmp"), (dato_j + 1, "key")), None, 4
                dato_a[dato_j + 1] = dato_a[dato_j]
                yield (list(dato_a), mk(dato_done, (dato_j + 1, "swap"), (dato_j, "cmp")),
                       (dato_ref, dato_c, f"Si: desplazo a pos {dato_j + 1}"), 5)
                yield list(dato_a), mk(dato_done, (dato_j + 1, "swap"), (dato_j, "cmp")), None, 6
                dato_j -= 1
            else:
                yield (list(dato_a), mk(dato_done, (dato_j, "cmp"), (dato_j + 1, "key")),
                       (dato_ref, dato_c, "No: se detiene"), 4)
                dato_cortado = True
                break
        if not dato_cortado:
            yield list(dato_a), mk(dato_done, (dato_j + 1, "key")), None, 4
        dato_a[dato_j + 1] = dato_clave
        yield (list(dato_a), mk(dato_done, (dato_j + 1, "key")),
               (dato_ref, "-", f"Inserta {dato_clave} en pos {dato_j + 1}"), 8)
        dato_done = set(range(dato_i + 1))


def shell(dato_a):
    dato_n = len(dato_a)
    yield list(dato_a), {}, None, 0
    dato_inc = dato_n // 2
    dato_ronda = 0
    while dato_inc > 0:
        dato_ronda += 1
        dato_ref = f"Ronda {dato_ronda} (inc={dato_inc})"
        yield list(dato_a), mk(set()), None, 1
        for dato_i in range(dato_inc, dato_n):
            dato_clave = dato_a[dato_i]
            dato_j = dato_i
            yield list(dato_a), mk(set(), (dato_i, "key")), None, 2
            yield (list(dato_a), mk(set(), (dato_i, "key")),
                   (dato_ref, f"clave = {dato_clave}", f"Tomo la clave de pos {dato_i}"), 3)
            yield list(dato_a), mk(set(), (dato_i, "key")), None, 4
            dato_cortado = False
            while dato_j >= dato_inc:
                dato_c = f"{dato_a[dato_j - dato_inc]} > {dato_clave}"
                if dato_a[dato_j - dato_inc] > dato_clave:
                    yield list(dato_a), mk(set(), (dato_j - dato_inc, "cmp"), (dato_j, "key")), None, 5
                    dato_a[dato_j] = dato_a[dato_j - dato_inc]
                    yield (list(dato_a), mk(set(), (dato_j, "swap"), (dato_j - dato_inc, "cmp")),
                           (dato_ref, dato_c, f"Si: desplazo a pos {dato_j}"), 6)
                    yield list(dato_a), mk(set(), (dato_j, "swap"), (dato_j - dato_inc, "cmp")), None, 7
                    dato_j -= dato_inc
                else:
                    yield (list(dato_a), mk(set(), (dato_j - dato_inc, "cmp"), (dato_j, "key")),
                           (dato_ref, dato_c, "No: se detiene"), 5)
                    dato_cortado = True
                    break
            if not dato_cortado:
                yield list(dato_a), mk(set(), (dato_j, "key")), None, 5
            dato_a[dato_j] = dato_clave
            yield (list(dato_a), mk(set(), (dato_j, "key")),
                   (dato_ref, "-", f"Inserta {dato_clave} en pos {dato_j}"), 9)
        dato_inc //= 2


def _particion(dato_a, dato_lo, dato_hi, dato_done, dato_st):
    dato_st["n"] += 1
    dato_ref = f"Particion {dato_st['n']} [{dato_lo}..{dato_hi}]"
    dato_pivote = dato_a[dato_hi]
    dato_i = dato_lo - 1
    yield list(dato_a), mk(dato_done, (dato_hi, "pivot")), None, 8
    yield (list(dato_a), mk(dato_done, (dato_hi, "pivot")),
           (dato_ref, f"pivote = {dato_pivote}", f"i = {dato_i}"), 9)
    yield list(dato_a), mk(dato_done, (dato_hi, "pivot")), None, 10
    yield list(dato_a), mk(dato_done, (dato_hi, "pivot")), None, 11
    for dato_j in range(dato_lo, dato_hi):
        dato_c = f"{dato_a[dato_j]} <= {dato_pivote}"
        if dato_a[dato_j] <= dato_pivote:
            yield list(dato_a), mk(dato_done, (dato_hi, "pivot"), (dato_j, "cmp")), None, 12
            dato_i += 1
            yield list(dato_a), mk(dato_done, (dato_hi, "pivot"), (dato_i, "key"), (dato_j, "cmp")), None, 13
            dato_a[dato_i], dato_a[dato_j] = dato_a[dato_j], dato_a[dato_i]
            yield (list(dato_a), mk(dato_done, (dato_hi, "pivot"), (dato_i, "swap"), (dato_j, "swap")),
                   (dato_ref, dato_c, f"Si: i={dato_i}, intercambio [{dato_i}] <-> [{dato_j}]"), 14)
        else:
            yield (list(dato_a), mk(dato_done, (dato_hi, "pivot"), (dato_j, "cmp")), (dato_ref, dato_c, "No"), 12)
    dato_p = dato_i + 1
    dato_a[dato_p], dato_a[dato_hi] = dato_a[dato_hi], dato_a[dato_p]
    dato_done.add(dato_p)
    yield (list(dato_a), mk(dato_done, (dato_p, "pivot")),
           (dato_ref, f"P = i+1 = {dato_i}+1 = {dato_p}", f"Intercambio [{dato_p}] <-> [{dato_hi}]"), 17)
    yield list(dato_a), mk(dato_done, (dato_p, "pivot")), None, 18
    return dato_p


def _qs(dato_a, dato_lo, dato_hi, dato_done, dato_st):
    if dato_lo < dato_hi:
        yield list(dato_a), mk(dato_done), None, 1
        yield list(dato_a), mk(dato_done), None, 2
        dato_p = yield from _particion(dato_a, dato_lo, dato_hi, dato_done, dato_st)
        yield list(dato_a), mk(dato_done), None, 3
        yield from _qs(dato_a, dato_lo, dato_p - 1, dato_done, dato_st)
        yield list(dato_a), mk(dato_done), None, 4
        yield from _qs(dato_a, dato_p + 1, dato_hi, dato_done, dato_st)
    elif dato_lo == dato_hi:
        dato_done.add(dato_lo)


def quick(dato_a):
    yield list(dato_a), mk(set()), None, 0
    yield from _qs(dato_a, 0, len(dato_a) - 1, set(), {"n": 0})


CONST_ALGORITMOS = {
    "Seleccion": seleccion,
    "Burbuja": burbuja,
    "Insercion": insercion,
    "Insercion con incremento": shell,
    "Quick Sort": quick,
}


# ----------------------------------------------------------------------
# Interfaz grafica
# ----------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Visualizador de ordenamientos")
        self.geometry("1420x800")
        self.minsize(1100, 680)
        self.configure(bg=CONST_BG)

        self.original = [64, 25, 12, 22, 11]
        self.estado = (list(self.original), {})
        self.gen = None
        self.algo = None
        self.corriendo = False
        self.after_id = None
        self.pasos = 0
        self.botones_algo = {}

        self._estilos()
        self._construir()
        self.mostrar_codigo(None)
        self.dibujar(*self.estado)

    # ---------- construccion ----------
    def _estilos(self):
        dato_st = ttk.Style(self)
        dato_st.theme_use("clam")
        dato_st.configure("Treeview", background=CONST_PANEL, fieldbackground=CONST_PANEL,
                     foreground=CONST_TXT, rowheight=24, borderwidth=0,
                     font=("Consolas", 10))
        dato_st.configure("Treeview.Heading", background=CONST_BTN_PURPLE, foreground="white",
                     font=("Segoe UI", 10, "bold"), relief="flat")
        dato_st.map("Treeview", background=[("selected", CONST_BTN_BLUE)])
        dato_st.map("Treeview.Heading", background=[("active", CONST_BTN_PURPLE_H)])
        dato_st.configure("Vertical.TScrollbar", background=CONST_PANEL2, troughcolor=CONST_PANEL,
                     bordercolor=CONST_PANEL, arrowcolor=CONST_TXT)

    def _boton(self, dato_padre, dato_texto, dato_comando, dato_color, dato_hover, dato_ancho=None):
        dato_b = tk.Button(dato_padre, text=dato_texto, command=dato_comando, bg=dato_color, fg="white",
                      activebackground=dato_hover, activeforeground="white",
                      relief="flat", bd=0, cursor="hand2", padx=12, pady=7,
                      font=("Segoe UI", 10, "bold"), width=dato_ancho)
        dato_b.bind("<Enter>", lambda dato_e: dato_b.config(bg=dato_hover) if dato_b["state"] != "disabled" else None)
        dato_b.bind("<Leave>", lambda dato_e: dato_b.config(bg=dato_b._color))
        dato_b._color = dato_color
        dato_b._hover = dato_hover
        return dato_b

    def _construir(self):
        # Titulo
        tk.Label(self, text="Visualizador de algoritmos de ordenamiento",
                 bg=CONST_BG, fg=CONST_TXT, font=("Segoe UI", 18, "bold")).pack(pady=(12, 2))
        tk.Label(self, text="Elige un metodo y mira como se ordenan las barras y que linea de C++ se ejecuta",
                 bg=CONST_BG, fg=CONST_MUTED, font=("Segoe UI", 10)).pack()

        # Entrada de valores
        dato_f1 = tk.Frame(self, bg=CONST_PANEL)
        dato_f1.pack(fill="x", padx=14, pady=(10, 4))
        tk.Label(dato_f1, text="Valores (separados por coma o espacio):", bg=CONST_PANEL,
                 fg=CONST_TXT, font=("Segoe UI", 10)).pack(side="left", padx=(10, 6), pady=10)
        self.entrada = tk.Entry(dato_f1, width=34, bg=CONST_PANEL2, fg="white",
                                insertbackground="white", relief="flat",
                                font=("Consolas", 11))
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.entrada.pack(side="left", padx=4, ipady=4)
        self.entrada.bind("<Return>", lambda dato_e: self.cargar())
        self._boton(dato_f1, "Cargar valores", self.cargar, CONST_BTN_BLUE, CONST_BTN_BLUE_H).pack(side="left", padx=6)
        self._boton(dato_f1, "Aleatorio", self.aleatorio, CONST_BTN_PURPLE, CONST_BTN_PURPLE_H).pack(side="left", padx=2)

        # Botones de algoritmos
        dato_f2 = tk.Frame(self, bg=CONST_BG)
        dato_f2.pack(fill="x", padx=14, pady=4)
        for dato_k, dato_nombre in enumerate(CONST_ALGORITMOS):
            dato_color, dato_hover = (CONST_BTN_PURPLE, CONST_BTN_PURPLE_H) if dato_k % 2 == 0 else (CONST_BTN_BLUE, CONST_BTN_BLUE_H)
            dato_b = self._boton(dato_f2, dato_nombre, lambda dato_n=dato_nombre: self.iniciar(dato_n), dato_color, dato_hover)
            dato_b.pack(side="left", expand=True, fill="x", padx=3)
            self.botones_algo[dato_nombre] = dato_b

        # Controles
        dato_f3 = tk.Frame(self, bg=CONST_BG)
        dato_f3.pack(fill="x", padx=14, pady=4)
        self.b_pausa = self._boton(dato_f3, "Pausar", self.pausar, CONST_PANEL2, CONST_BTN_PURPLE)
        self.b_pausa.pack(side="left", padx=3)
        self.b_paso = self._boton(dato_f3, "Paso a paso", self.un_paso, CONST_PANEL2, CONST_BTN_BLUE)
        self.b_paso.pack(side="left", padx=3)
        self._boton(dato_f3, "Reiniciar", self.reiniciar, CONST_PANEL2, CONST_BTN_PURPLE).pack(side="left", padx=3)
        tk.Label(dato_f3, text="Velocidad:", bg=CONST_BG, fg=CONST_TXT,
                 font=("Segoe UI", 10)).pack(side="left", padx=(24, 4))
        self.vel = tk.Scale(dato_f3, from_=1, to=100, orient="horizontal", length=200,
                            bg=CONST_BG, fg=CONST_TXT, troughcolor=CONST_PANEL2, highlightthickness=0,
                            activebackground=CONST_BTN_PURPLE_H, bd=0)
        self.vel.set(60)
        self.vel.pack(side="left")
        self.lbl_estado = tk.Label(dato_f3, text="Listo", bg=CONST_BG, fg=CONST_MUTED,
                                   font=("Segoe UI", 10, "italic"))
        self.lbl_estado.pack(side="right", padx=8)

        # Cuerpo: izquierda (barras + tabla) y derecha (codigo C++)
        dato_cuerpo = tk.Frame(self, bg=CONST_BG)
        dato_cuerpo.pack(fill="both", expand=True, padx=14, pady=(2, 12))

        dato_der = tk.Frame(dato_cuerpo, bg=CONST_PANEL)
        dato_der.pack(side="right", fill="y", padx=(10, 0))
        dato_izq = tk.Frame(dato_cuerpo, bg=CONST_BG)
        dato_izq.pack(side="left", fill="both", expand=True)

        # --- izquierda: canvas, leyenda, tabla
        self.canvas = tk.Canvas(dato_izq, bg=CONST_PANEL, height=300, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, pady=(4, 2))
        self.canvas.bind("<Configure>", lambda dato_e: self.dibujar(*self.estado))

        dato_f4 = tk.Frame(dato_izq, bg=CONST_BG)
        dato_f4.pack(fill="x")
        for dato_clave, dato_texto in CONST_LEYENDA:
            tk.Label(dato_f4, bg=CONST_COLORES[dato_clave], width=2).pack(side="left", padx=(8, 3), pady=4)
            tk.Label(dato_f4, text=dato_texto, bg=CONST_BG, fg=CONST_MUTED,
                     font=("Segoe UI", 9)).pack(side="left")

        dato_f5 = tk.Frame(dato_izq, bg=CONST_BG)
        dato_f5.pack(fill="both", expand=True, pady=(4, 0))
        tk.Label(dato_f5, text="Prueba de escritorio", bg=CONST_BG, fg=CONST_TXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        dato_cols = ("paso", "ref", "comp", "accion", "arreglo")
        self.tabla = ttk.Treeview(dato_f5, columns=dato_cols, show="headings", height=7)
        for dato_c, dato_t, dato_w in zip(dato_cols, ("Paso", "Referencia", "Comparacion", "Accion", "Arreglo"),
                           (45, 170, 120, 220, 300)):
            self.tabla.heading(dato_c, text=dato_t)
            self.tabla.column(dato_c, width=dato_w, anchor="w")
        self.tabla.tag_configure("par", background=CONST_PANEL)
        self.tabla.tag_configure("impar", background="#241c52")
        self.tabla.tag_configure("mov", foreground="#d8b4fe")
        dato_sb = ttk.Scrollbar(dato_f5, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=dato_sb.set)
        dato_sb.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- derecha: codigo C++
        dato_cab = tk.Frame(dato_der, bg=CONST_PANEL)
        dato_cab.pack(fill="x", padx=8, pady=(8, 4))
        self.lbl_codigo = tk.Label(dato_cab, text="Codigo C++", bg=CONST_PANEL, fg=CONST_TXT,
                                   font=("Segoe UI", 11, "bold"))
        self.lbl_codigo.pack(side="left")
        self._boton(dato_cab, "Copiar", self.copiar_codigo, CONST_BTN_BLUE, CONST_BTN_BLUE_H).pack(side="right")

        dato_marco = tk.Frame(dato_der, bg=CONST_PANEL)
        dato_marco.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.codigo = tk.Text(dato_marco, width=54, bg="#17123a", fg=CONST_TXT, relief="flat",
                              font=("Consolas", 11), wrap="none", cursor="arrow",
                              padx=6, pady=6, spacing1=2, spacing3=2,
                              selectbackground=CONST_BTN_BLUE, highlightthickness=0)
        dato_sy = ttk.Scrollbar(dato_marco, orient="vertical", command=self.codigo.yview)
        dato_sx = ttk.Scrollbar(dato_marco, orient="horizontal", command=self.codigo.xview)
        self.codigo.configure(yscrollcommand=dato_sy.set, xscrollcommand=dato_sx.set)
        dato_sy.pack(side="right", fill="y")
        dato_sx.pack(side="bottom", fill="x")
        self.codigo.pack(side="left", fill="both", expand=True)
        # etiquetas de color (la ultima creada tiene mayor prioridad)
        self.codigo.tag_configure("num", foreground="#6f64b5")
        self.codigo.tag_configure("kw", foreground="#9d8cff")
        self.codigo.tag_configure("tipo", foreground="#4cc9f0")
        self.codigo.tag_configure("lit", foreground="#d8b4fe")
        self.codigo.tag_configure("actual", background="#6d4aff", foreground="#ffffff")

    # ---------- panel de codigo ----------
    def mostrar_codigo(self, dato_nombre):
        dato_t = self.codigo
        dato_t.config(state="normal")
        dato_t.delete("1.0", "end")
        if dato_nombre is None:
            self.lbl_codigo.config(text="Codigo C++")
            dato_t.insert("1.0", "\n  Elige un metodo para ver\n  su codigo en C++ aqui.\n\n"
                            "  La linea que se esta\n  ejecutando se ilumina.")
            dato_t.tag_add("lit", "1.0", "end")
            dato_t.config(state="disabled")
            return
        self.lbl_codigo.config(text=f"Codigo C++ - {dato_nombre}")
        dato_lineas = CONST_CODIGO[dato_nombre]
        for dato_k, dato_linea in enumerate(dato_lineas, start=1):
            dato_t.insert("end", f"{dato_k:>2}  {dato_linea}\n")
        # colores de sintaxis
        for dato_k, dato_linea in enumerate(dato_lineas, start=1):
            dato_t.tag_add("num", f"{dato_k}.0", f"{dato_k}.2")
            for dato_patron, dato_tag in ((r"\b(for|while|if|else|return|break)\b", "kw"),
                                (r"\b(void|int|bool)\b", "tipo"),
                                (r"\b(true|false)\b|\b\d+\b", "lit")):
                for dato_m in re.finditer(dato_patron, dato_linea):
                    dato_t.tag_add(dato_tag, f"{dato_k}.{dato_m.start() + 4}", f"{dato_k}.{dato_m.end() + 4}")
        dato_t.config(state="disabled")

    def resaltar(self, dato_linea):
        dato_t = self.codigo
        dato_t.tag_remove("actual", "1.0", "end")
        if dato_linea is None:
            return
        dato_n = dato_linea + 1
        dato_t.tag_add("actual", f"{dato_n}.0", f"{dato_n}.end+1c")
        dato_t.see(f"{dato_n}.0")

    def copiar_codigo(self):
        if self.algo is None:
            messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
            return
        self.clipboard_clear()
        self.clipboard_append("\n".join(CONST_CODIGO[self.algo]))
        self.lbl_estado.config(text="Codigo C++ copiado al portapapeles")

    # ---------- datos ----------
    def _leer_valores(self):
        dato_txt = self.entrada.get().replace(",", " ").split()
        try:
            dato_vals = [int(dato_x) for dato_x in dato_txt]
        except ValueError:
            messagebox.showerror("Valores no validos", "Escribe solo numeros enteros.")
            return None
        if not 2 <= len(dato_vals) <= 30:
            messagebox.showerror("Cantidad no valida", "Ingresa entre 2 y 30 valores.")
            return None
        return dato_vals

    def cargar(self):
        dato_vals = self._leer_valores()
        if dato_vals is None:
            return
        self.original = dato_vals
        self.reiniciar()

    def aleatorio(self):
        dato_n = random.randint(8, 15)
        self.original = random.sample(range(5, 100), dato_n)
        self.entrada.delete(0, "end")
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.reiniciar()

    # ---------- dibujo ----------
    def dibujar(self, dato_arr, dato_marcas):
        self.estado = (dato_arr, dato_marcas)
        dato_c = self.canvas
        dato_c.delete("all")
        dato_w, dato_h = dato_c.winfo_width(), dato_c.winfo_height()
        if dato_w < 50 or dato_h < 50 or not dato_arr:
            return
        dato_n = len(dato_arr)
        dato_margen, dato_arriba, dato_abajo = 24, 26, 26
        dato_bw = (dato_w - 2 * dato_margen) / dato_n
        dato_lo, dato_hi = min(dato_arr), max(dato_arr)
        dato_rango = dato_hi - dato_lo + 1
        dato_base = dato_h - dato_abajo
        dato_alto = dato_h - dato_arriba - dato_abajo
        dato_tam = max(7, min(13, int(dato_bw / 3.2)))
        for dato_i, dato_v in enumerate(dato_arr):
            dato_x0 = dato_margen + dato_i * dato_bw + dato_bw * 0.08
            dato_x1 = dato_margen + (dato_i + 1) * dato_bw - dato_bw * 0.08
            dato_y0 = dato_base - dato_alto * (dato_v - dato_lo + 1) / dato_rango
            dato_rol = dato_marcas.get(dato_i, "normal")
            dato_borde = "#ffffff" if dato_rol in ("swap", "pivot", "key") else CONST_COLORES[dato_rol]
            dato_c.create_rectangle(dato_x0, dato_y0, dato_x1, dato_base, fill=CONST_COLORES[dato_rol], outline=dato_borde,
                               width=2 if dato_borde == "#ffffff" else 1)
            dato_c.create_text((dato_x0 + dato_x1) / 2, dato_y0 - 9, text=str(dato_v), fill=CONST_TXT,
                          font=("Segoe UI", dato_tam, "bold"))
            dato_c.create_text((dato_x0 + dato_x1) / 2, dato_base + 12, text=str(dato_i), fill=CONST_MUTED,
                          font=("Segoe UI", max(7, dato_tam - 2)))

    # ---------- ejecucion ----------
    def _cancelar(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.corriendo = False

    def _marcar_boton(self, dato_nombre):
        for dato_n, dato_b in self.botones_algo.items():
            dato_b.config(relief="sunken" if dato_n == dato_nombre else "flat")

    def _preparar(self, dato_nombre):
        self._cancelar()
        self.algo = dato_nombre
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        dato_trabajo = list(self.original)
        self.gen = CONST_ALGORITMOS[dato_nombre](dato_trabajo)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(dato_nombre)
        self._marcar_boton(dato_nombre)
        self.lbl_estado.config(text=f"{dato_nombre}: inicial {self.original}")

    def iniciar(self, dato_nombre):
        self._preparar(dato_nombre)
        self.corriendo = True
        self.b_pausa.config(text="Pausar")
        self._tick()

    def _tick(self):
        if not self.corriendo:
            return
        if self._paso():
            dato_delay = 1060 - self.vel.get() * 10
            self.after_id = self.after(dato_delay, self._tick)

    def _paso(self):
        if self.gen is None:
            return False
        try:
            dato_arr, dato_marcas, dato_fila, dato_linea = next(self.gen)
        except StopIteration:
            self._terminar()
            return False
        self.dibujar(dato_arr, dato_marcas)
        self.resaltar(dato_linea)
        if dato_fila:
            self.pasos += 1
            dato_ref, dato_comp, dato_acc = dato_fila
            dato_n = len(self.tabla.get_children())
            tags = ["par" if dato_n % 2 == 0 else "impar"]
            if any(dato_p in dato_acc for dato_p in ("ntercambio", "splazo", "nserta")):
                tags.append("mov")
            self.tabla.insert("", "end", values=(self.pasos, dato_ref, dato_comp, dato_acc,
                                                 "[" + ", ".join(map(str, dato_arr)) + "]"),
                              tags=tags)
            self.tabla.yview_moveto(1)
            self.lbl_estado.config(text=f"{self.algo}: paso {self.pasos}")
        return True

    def _terminar(self):
        self._cancelar()
        self.gen = None
        dato_arr = self.estado[0]
        self.dibujar(dato_arr, {dato_i: "sorted" for dato_i in range(len(dato_arr))})
        self.resaltar(None)
        self.lbl_estado.config(text=f"{self.algo}: ordenado en {self.pasos} pasos")
        self.b_pausa.config(text="Pausar")

    def pausar(self):
        if self.gen is None:
            return
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        else:
            self.corriendo = True
            self.b_pausa.config(text="Pausar")
            self._tick()

    def un_paso(self):
        if self.gen is None:
            if self.algo is None:
                messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
                return
            self._preparar(self.algo)
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        self._paso()

    def reiniciar(self):
        self._cancelar()
        self.gen = None
        self.algo = None
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        self._marcar_boton(None)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(None)
        self.lbl_estado.config(text="Listo")
        self.b_pausa.config(text="Pausar")


if __name__ == "__main__":
    App().mainloop()
