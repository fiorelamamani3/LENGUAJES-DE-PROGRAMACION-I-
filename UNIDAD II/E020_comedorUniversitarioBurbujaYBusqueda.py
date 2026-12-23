import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import random
import statistics
import difflib
from datetime import datetime

# Datos iniciales de ejemplo (puedes agregar, editar o borrar platos en vivo)
CONST_PLATOS_INICIALES = [
    ["Ceviche Clásico", 28.0, 12],   # Ingreso: 336.0
    ["Lomo Saltado", 26.0, 10],      # Ingreso: 260.0
    ["Ají de Gallina", 20.0, 12],    # Ingreso: 240.0
    ["Arroz con Pollo", 15.0, 15],   # Ingreso: 225.0
    ["Causa Rellena", 12.0, 14],     # Ingreso: 168.0
    ["Anticuchos", 22.0, 8],         # Ingreso: 176.0
]

CONST_POOL_PLATOS = [
    "Ceviche Clásico", "Lomo Saltado", "Ají de Gallina", "Arroz con Pollo",
    "Causa Rellena", "Anticuchos", "Rocoto Relleno", "Pachamanca", "Trucha Frita",
    "Chairo Puneño", "Cuy Chactado", "Tallarín Saltado", "Papa a la Huancaína",
    "Sopa Wantán", "Pollo a la Brasa", "Tacu Tacu", "Cau Cau", "Parihuela",
]

CONST_UMBRAL_DEFECTO = 250.0


# ==============================================================================
# ALGORITMOS: BURBUJA CON BANDERA (2 CRITERIOS) Y BÚSQUEDA SECUENCIAL
# ==============================================================================
def burbuja_bandera_dos_criterios(dato_platos, dato_frames=None):
    """
    Ordena de MAYOR a MENOR usando dos criterios:
      Criterio 1: Ingreso total (índice 3), descendente.
      Criterio 2: Unidades vendidas (índice 2), descendente (desempate).
    Si 'frames' es una lista, guarda cada comparación para animarla/explicarla:
      (copia_del_arreglo, j, hubo_intercambio, numero_de_pasada)
    Retorna: (lista_ordenada, comparaciones, intercambios, pasadas)
    """
    dato_arr = [dato_fila[:] for dato_fila in dato_platos]
    n = len(dato_arr)
    dato_comparaciones = 0
    dato_intercambios = 0
    dato_pasadas = 0

    if dato_frames is not None:
        dato_frames.append(([dato_f[:] for dato_f in dato_arr], None, False, 0))

    for dato_i in range(n - 1):
        dato_bandera_cambio = False
        dato_pasadas += 1
        for dato_j in range(n - 1 - dato_i):
            dato_comparaciones += 1
            dato_actual = (dato_arr[dato_j][3], dato_arr[dato_j][2])
            dato_siguiente = (dato_arr[dato_j + 1][3], dato_arr[dato_j + 1][2])
            dato_cambio = dato_actual < dato_siguiente

            if dato_cambio:
                dato_arr[dato_j], dato_arr[dato_j + 1] = dato_arr[dato_j + 1], dato_arr[dato_j]
                dato_intercambios += 1
                dato_bandera_cambio = True

            if dato_frames is not None:
                dato_frames.append(([dato_f[:] for dato_f in dato_arr], dato_j, dato_cambio, dato_pasadas))

        if not dato_bandera_cambio:
            break

    return dato_arr, dato_comparaciones, dato_intercambios, dato_pasadas


def busqueda_secuencial_nombre(dato_ranking, dato_nombre_buscado):
    """Retorna: (puesto_1_based_o_None, plato_o_None, pasos_recorridos)"""
    dato_objetivo = dato_nombre_buscado.strip().lower()
    dato_pasos = 0
    for dato_idx, dato_plato in enumerate(dato_ranking):
        dato_pasos += 1
        if dato_plato[0].strip().lower() == dato_objetivo:
            return dato_idx + 1, dato_plato, dato_pasos
    return None, None, dato_pasos


def busqueda_secuencial_primer_menor_umbral(dato_ranking, dato_umbral=250.0):
    """Primer plato del ranking con ingreso < umbral. Retorna (puesto, plato, pasos)"""
    dato_pasos = 0
    for dato_idx, dato_plato in enumerate(dato_ranking):
        dato_pasos += 1
        if dato_plato[3] < dato_umbral:
            return dato_idx + 1, dato_plato, dato_pasos
    return None, None, dato_pasos


def busqueda_secuencial_todos_menor_umbral(dato_ranking, dato_umbral=250.0):
    """Todos los platos con ingreso < umbral. Retorna (lista_de_(puesto, plato), pasos)"""
    dato_encontrados = []
    dato_pasos = 0
    for dato_idx, dato_plato in enumerate(dato_ranking):
        dato_pasos += 1
        if dato_plato[3] < dato_umbral:
            dato_encontrados.append((dato_idx + 1, dato_plato))
    return dato_encontrados, dato_pasos


# ==============================================================================
# TOOLTIP SENCILLO
# ==============================================================================
class Tooltip:
    def __init__(self, dato_widget, dato_texto):
        self.widget = dato_widget
        self.texto = dato_texto
        self.tip = None
        dato_widget.bind("<Enter>", self.mostrar, add="+")
        dato_widget.bind("<Leave>", self.ocultar, add="+")

    def mostrar(self, _=None):
        if self.tip:
            return
        dato_x = self.widget.winfo_rootx() + 10
        dato_y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{dato_x}+{dato_y}")
        tk.Label(self.tip, text=self.texto, bg="#FDE68A", fg="#1E1B4B",
                 font=("Segoe UI", 8), padx=6, pady=2, relief="solid", bd=1).pack()

    def ocultar(self, _=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None


# ==============================================================================
# INTERFAZ GRÁFICA DINÁMICA (TONOS AZULES Y MORADOS)
# ==============================================================================
class AppRankingPlatosDinamico:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("Ranking de Platos Dinámico PRO - Burbuja con Bandera & Búsqueda")
        self.root.geometry("1300x840")
        self.root.minsize(1100, 740)

        # Paleta Azul y Morado
        self.c_bg = "#0E0B24"
        self.c_panel = "#1A153E"
        self.c_card = "#251E54"
        self.c_header = "#3B0764"
        self.c_btn_morado = "#7C3AED"
        self.c_btn_azul = "#2563EB"
        self.c_btn_rosa = "#DB2777"
        self.c_btn_gris = "#4338CA"
        self.c_lavanda = "#C4B5FD"
        self.c_celeste = "#7DD3FC"
        self.c_texto = "#F8FAFC"

        self.platos_base = [dato_fila[:] for dato_fila in CONST_PLATOS_INICIALES]
        self.historial = []            # pila para deshacer
        self.resaltados = set()        # puestos resaltados
        self.umbral_actual = CONST_UMBRAL_DEFECTO
        self.frames = []
        self.original = []
        self.anim_data = None
        self.anim_hl = None
        self.anim_job = None
        self.anim_i = 0
        self.animando = False
        self.barras = []
        self.reporte_plano = ""

        self.var_umbral = tk.StringVar(value="250")
        self.var_filtro = tk.StringVar()
        self.var_metrica = tk.StringVar(value="ingreso")
        self.var_vel = tk.IntVar(value=450)

        self.construir_menu()
        self.construir_ui()
        self.configurar_atajos()
        self.recalcular_todo()
        self.actualizar_reloj()
        self.status("Listo ✨ Agrega platos, ordena y busca. (Ayuda → Atajos de teclado)")

    # ------------------------------------------------------------------ utilidades UI
    def boton(self, dato_parent, dato_texto, dato_color, dato_comando, dato_tip=None, **dato_kw):
        dato_b = tk.Button(dato_parent, text=dato_texto, bg=dato_color, fg="white", activebackground=self.c_lavanda,
                      activeforeground="#1E1B4B", font=("Segoe UI", 9, "bold"), relief="flat",
                      padx=dato_kw.pop("padx", 10), pady=dato_kw.pop("pady", 4), cursor="hand2",
                      command=dato_comando, **dato_kw)
        if dato_tip:
            Tooltip(dato_b, dato_tip)
        return dato_b

    def status(self, dato_texto):
        self.lbl_status.config(text=dato_texto)

    def actualizar_reloj(self):
        self.lbl_reloj.config(text=datetime.now().strftime("📅 %d/%m/%Y  🕒 %H:%M:%S"))
        self.root.after(1000, self.actualizar_reloj)

    def crear_texto(self, dato_parent):
        dato_marco = tk.Frame(dato_parent, bg=self.c_card)
        dato_sb = tk.Scrollbar(dato_marco)
        dato_sb.pack(side="right", fill="y")
        dato_txt = tk.Text(dato_marco, bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9.5), wrap="word",
                      relief="flat", padx=10, pady=8, yscrollcommand=dato_sb.set, state="disabled")
        dato_txt.pack(side="left", fill="both", expand=True)
        dato_sb.config(command=dato_txt.yview)
        dato_txt.tag_configure("h", foreground=self.c_lavanda, font=("Segoe UI", 10.5, "bold"))
        dato_txt.tag_configure("ok", foreground="#86EFAC")
        dato_txt.tag_configure("warn", foreground="#F9A8D4")
        dato_txt.tag_configure("info", foreground=self.c_celeste)
        dato_txt.tag_configure("dim", foreground="#94A3B8", font=("Segoe UI", 8.5, "italic"))
        dato_txt.tag_configure("n", foreground=self.c_texto)
        return dato_marco, dato_txt

    def escribir(self, dato_txt, dato_partes):
        dato_txt.config(state="normal")
        dato_txt.delete("1.0", tk.END)
        for dato_contenido, dato_tag in dato_partes:
            dato_txt.insert(tk.END, dato_contenido, dato_tag)
        dato_txt.config(state="disabled")

    # ------------------------------------------------------------------ menú
    def construir_menu(self):
        dato_barra = tk.Menu(self.root)
        dato_m_arch = tk.Menu(dato_barra, tearoff=0)
        dato_m_arch.add_command(label="📂 Importar CSV…", command=self.importar_csv)
        dato_m_arch.add_command(label="💾 Exportar ranking a CSV…  (Ctrl+S)", command=self.exportar_csv)
        dato_m_arch.add_command(label="📝 Exportar reporte a TXT…", command=self.exportar_reporte)
        dato_m_arch.add_separator()
        dato_m_arch.add_command(label="Salir", command=self.root.destroy)
        dato_barra.add_cascade(label="Archivo", menu=dato_m_arch)

        dato_m_edit = tk.Menu(dato_barra, tearoff=0)
        dato_m_edit.add_command(label="↶ Deshacer  (Ctrl+Z)", command=self.deshacer)
        dato_m_edit.add_command(label="🎲 Datos aleatorios  (Ctrl+R)", command=self.datos_aleatorios)
        dato_m_edit.add_command(label="↺ Restaurar ejemplo  (F5)", command=self.restaurar_ejemplo)
        dato_barra.add_cascade(label="Edición", menu=dato_m_edit)

        dato_m_ayuda = tk.Menu(dato_barra, tearoff=0)
        dato_m_ayuda.add_command(label="⌨️ Atajos de teclado", command=self.mostrar_atajos)
        dato_m_ayuda.add_command(label="ℹ️ Acerca del algoritmo", command=self.mostrar_acerca)
        dato_barra.add_cascade(label="Ayuda", menu=dato_m_ayuda)
        self.root.config(menu=dato_barra)

    def mostrar_atajos(self):
        messagebox.showinfo(
            "Atajos de teclado",
            "Enter (en formulario)  →  Guardar / Añadir\n"
            "Enter (en búsqueda)  →  Buscar plato\n"
            "Supr  →  Eliminar plato(s) seleccionado(s)\n"
            "Ctrl+Z  →  Deshacer\n"
            "Ctrl+S  →  Exportar CSV\n"
            "Ctrl+R  →  Datos aleatorios\n"
            "F5  →  Restaurar ejemplo\n"
            "Esc  →  Limpiar resaltado y campos\n"
            "Doble clic en fila  →  Resaltar en el gráfico\n"
            "Clic derecho en fila  →  Menú contextual\n"
            "Clic en una barra  →  Resalta ese plato"
        )

    def mostrar_acerca(self):
        messagebox.showinfo(
            "Burbuja con bandera",
            "Burbuja con bandera compara pares adyacentes y los intercambia si están\n"
            "en el orden incorrecto. Si en una pasada NO hubo intercambios, la bandera\n"
            "queda en falso y el algoritmo se detiene antes.\n\n"
            "Criterios (de mayor a menor):\n  1° Ingreso total (precio × unidades)\n  2° Unidades vendidas (desempate)\n\n"
            "Mejor caso: n-1 comparaciones, 0 intercambios, 1 pasada.\n"
            "Peor caso: n(n-1)/2 comparaciones e intercambios."
        )

    # ------------------------------------------------------------------ construcción
    def construir_ui(self):
        # Encabezado
        dato_header = tk.Frame(self.root, bg=self.c_header, pady=10, padx=20)
        dato_header.pack(fill="x")
        tk.Label(
            dato_header,
            text="🍽️ RANKING DINÁMICO DE PLATOS • BURBUJA CON BANDERA & BÚSQUEDA SECUENCIAL",
            font=("Segoe UI", 14, "bold"), bg=self.c_header, fg="#F3E8FF"
        ).pack(side="left")

        # Barra de herramientas
        dato_tools = tk.Frame(self.root, bg=self.c_panel, padx=14, pady=6)
        dato_tools.pack(fill="x")
        for dato_texto, dato_color, dato_cmd, dato_tip in [
            ("↶ Deshacer", self.c_btn_gris, self.deshacer, "Revierte el último cambio (Ctrl+Z)"),
            ("↺ Restaurar", "#4C1D95", self.restaurar_ejemplo, "Vuelve a los 6 platos de ejemplo (F5)"),
            ("🎲 Aleatorio", self.c_btn_morado, self.datos_aleatorios, "Genera platos y ventas al azar (Ctrl+R)"),
            ("📂 Importar CSV", self.c_btn_azul, self.importar_csv, "Columnas: Plato, Precio, Unidades"),
            ("💾 Exportar CSV", self.c_btn_azul, self.exportar_csv, "Guarda el ranking actual (Ctrl+S)"),
            ("📝 Exportar reporte", self.c_btn_morado, self.exportar_reporte, "Guarda el reporte completo en .txt"),
            ("🧹 Limpiar resaltado", self.c_btn_rosa, self.limpiar_resaltado, "Quita los resaltados (Esc)"),
        ]:
            self.boton(dato_tools, dato_texto, dato_color, dato_cmd, dato_tip).pack(side="left", padx=(0, 6))

        # Barra de estado (abajo)
        dato_barra = tk.Frame(self.root, bg=self.c_header, padx=12, pady=4)
        dato_barra.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(dato_barra, text="", bg=self.c_header, fg="#F3E8FF", font=("Segoe UI", 9), anchor="w")
        self.lbl_status.pack(side="left", fill="x", expand=True)
        self.lbl_reloj = tk.Label(dato_barra, text="", bg=self.c_header, fg=self.c_celeste, font=("Segoe UI", 9, "bold"))
        self.lbl_reloj.pack(side="right")

        # Cuerpo principal
        dato_main = tk.Frame(self.root, bg=self.c_bg, padx=14, pady=12)
        dato_main.pack(fill="both", expand=True)

        dato_left = tk.Frame(dato_main, bg=self.c_bg)
        dato_left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        dato_right = tk.Frame(dato_main, bg=self.c_panel, padx=12, pady=12, width=500)
        dato_right.pack(side="right", fill="both")
        dato_right.pack_propagate(False)

        self.construir_formulario(dato_left)
        self.construir_tabla(dato_left)
        self.construir_grafico(dato_left)
        self.construir_panel_derecho(dato_right)

    def construir_formulario(self, dato_left):
        dato_form_box = tk.LabelFrame(
            dato_left, text=" ➕ Gestión Dinámica de Platos (Agregar / Actualizar / Eliminar) ",
            font=("Segoe UI", 10, "bold"), bg=self.c_panel, fg=self.c_celeste,
            bd=1, relief="solid", padx=10, pady=8)
        dato_form_box.pack(fill="x", pady=(0, 8))

        def lbl(dato_txt, dato_c):
            tk.Label(dato_form_box, text=dato_txt, bg=self.c_panel, fg=self.c_texto,
                     font=("Segoe UI", 9)).grid(row=0, column=dato_c, padx=(0, 4))

        def ent(dato_w, dato_c):
            dato_e = tk.Entry(dato_form_box, width=dato_w, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9))
            dato_e.grid(row=0, column=dato_c, padx=(0, 10))
            dato_e.bind("<Return>", lambda dato_ev: self.guardar_plato())
            return dato_e

        lbl("Plato:", 0); self.ent_nombre = ent(18, 1)
        lbl("Precio (S/):", 2); self.ent_precio = ent(8, 3)
        lbl("Unidades:", 4); self.ent_unidades = ent(8, 5)

        self.boton(dato_form_box, "Guardar / Añadir", self.c_btn_morado, self.guardar_plato,
                   "Si el plato ya existe, lo actualiza", padx=8, pady=3).grid(row=0, column=6, padx=(0, 5))
        self.boton(dato_form_box, "Eliminar Sel.", self.c_btn_azul, self.eliminar_seleccionado,
                   "Elimina los platos seleccionados (Supr)", padx=8, pady=3).grid(row=0, column=7, padx=(0, 5))
        self.boton(dato_form_box, "✖ Campos", self.c_btn_gris, self.limpiar_campos,
                   "Vacía el formulario", padx=8, pady=3).grid(row=0, column=8)

    def construir_tabla(self, dato_left):
        dato_fila_titulo = tk.Frame(dato_left, bg=self.c_bg)
        dato_fila_titulo.pack(fill="x", pady=(2, 4))
        tk.Label(
            dato_fila_titulo,
            text="🏆 Ranking (1° Ingreso ↓ | 2° Unidades ↓)",
            font=("Segoe UI", 10.5, "bold"), bg=self.c_bg, fg=self.c_lavanda
        ).pack(side="left")

        dato_ent_f = tk.Entry(dato_fila_titulo, textvariable=self.var_filtro, width=18, bg=self.c_panel, fg="white",
                         insertbackground="white", font=("Segoe UI", 9))
        dato_ent_f.pack(side="right")
        tk.Label(dato_fila_titulo, text="🔍 Filtrar:", bg=self.c_bg, fg=self.c_celeste,
                 font=("Segoe UI", 9)).pack(side="right", padx=(0, 4))
        self.var_filtro.trace_add("write", lambda *dato_a: self.actualizar_tabla())

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("MoradoAzul.Treeview", background=self.c_panel, foreground=self.c_texto,
                        fieldbackground=self.c_panel, rowheight=26, font=("Segoe UI", 9.5))
        style.configure("MoradoAzul.Treeview.Heading", background="#4C1D95", foreground="#F3E8FF",
                        font=("Segoe UI", 9.5, "bold"))
        style.map("MoradoAzul.Treeview", background=[("selected", "#6D28D9")])
        style.configure("TNotebook", background=self.c_panel, borderwidth=0)
        style.configure("TNotebook.Tab", background="#312E81", foreground="#E0E7FF",
                        padding=(10, 4), font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", self.c_btn_morado)])

        dato_cont = tk.Frame(dato_left, bg=self.c_bg)
        dato_cont.pack(fill="x", pady=(0, 8))
        dato_cols = ("Puesto", "Plato", "Precio (S/)", "Unidades", "Ingreso (S/)", "% Total", "vs Promedio")
        self.tree = ttk.Treeview(dato_cont, columns=dato_cols, show="headings", height=7,
                                 style="MoradoAzul.Treeview", selectmode="extended")
        dato_anchos = [80, 150, 85, 75, 95, 70, 105]
        for dato_col, dato_w in zip(dato_cols, dato_anchos):
            self.tree.heading(dato_col, text=dato_col)
            self.tree.column(dato_col, anchor="center" if dato_col != "Plato" else "w", width=dato_w)
        dato_sb = ttk.Scrollbar(dato_cont, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=dato_sb.set)
        self.tree.pack(side="left", fill="x", expand=True)
        dato_sb.pack(side="right", fill="y")

        self.tree.tag_configure("destacado", background="#5B21B6", foreground="#FFFBEB")
        self.tree.tag_configure("bajo_umbral", background="#1E3A8A", foreground="#E0F2FE")
        self.tree.tag_configure("podio", foreground="#FDE68A")
        self.tree.bind("<<TreeviewSelect>>", self.on_select_fila)
        self.tree.bind("<Delete>", lambda dato_e: self.eliminar_seleccionado())
        self.tree.bind("<Double-1>", self.doble_clic_fila)
        self.tree.bind("<Button-3>", self.menu_contextual)
        self.tree.bind("<Button-2>", self.menu_contextual)

        self.menu_ctx = tk.Menu(self.root, tearoff=0)
        self.menu_ctx.add_command(label="✏️ Cargar en el formulario", command=self.ctx_cargar)
        self.menu_ctx.add_command(label="⭐ Resaltar en el gráfico", command=self.ctx_resaltar)
        self.menu_ctx.add_command(label="📋 Copiar nombre", command=self.ctx_copiar)
        self.menu_ctx.add_separator()
        self.menu_ctx.add_command(label="🗑️ Eliminar", command=self.eliminar_seleccionado)

    def construir_grafico(self, dato_left):
        dato_fila = tk.Frame(dato_left, bg=self.c_bg)
        dato_fila.pack(fill="x", pady=(0, 4))
        tk.Label(dato_fila, text="📊 Gráfico dinámico", font=("Segoe UI", 10, "bold"),
                 bg=self.c_bg, fg=self.c_celeste).pack(side="left")
        for dato_texto, dato_valor in [("Ingreso (S/)", "ingreso"), ("Unidades", "unidades")]:
            tk.Radiobutton(dato_fila, text=dato_texto, value=dato_valor, variable=self.var_metrica, bg=self.c_bg,
                           fg=self.c_texto, selectcolor=self.c_card, activebackground=self.c_bg,
                           activeforeground=self.c_lavanda, font=("Segoe UI", 9),
                           command=self.dibujar_grafico).pack(side="left", padx=(10, 0))
        tk.Label(dato_fila, text="Línea rosa = promedio | Celeste = umbral | Azul ≥ umbral | Morado < umbral",
                 bg=self.c_bg, fg="#94A3B8", font=("Segoe UI", 8)).pack(side="right")

        self.canvas = tk.Canvas(dato_left, bg=self.c_panel, height=250, highlightthickness=1,
                                highlightbackground="#6D28D9")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda dato_e: self.dibujar_grafico())
        self.canvas.bind("<Button-1>", self.click_grafico)

    def construir_panel_derecho(self, dato_right):
        # ---- búsqueda
        dato_search_box = tk.Frame(dato_right, bg=self.c_card, padx=10, pady=10)
        dato_search_box.pack(fill="x", pady=(0, 8))
        tk.Label(dato_search_box, text="🔎 Búsqueda Secuencial en Vivo", font=("Segoe UI", 10, "bold"),
                 bg=self.c_card, fg="#EDE9FE").pack(anchor="w")

        dato_row_b = tk.Frame(dato_search_box, bg=self.c_card)
        dato_row_b.pack(fill="x", pady=(6, 0))
        self.ent_buscar = tk.Entry(dato_row_b, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9.5))
        self.ent_buscar.insert(0, "Ceviche Clásico")
        self.ent_buscar.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.ent_buscar.bind("<Return>", lambda dato_e: self.buscar_plato_interactivo())
        self.boton(dato_row_b, "Buscar plato", self.c_btn_morado, self.buscar_plato_interactivo,
                   "Búsqueda secuencial por nombre (Enter)", padx=8).pack(side="left")

        dato_row_u = tk.Frame(dato_search_box, bg=self.c_card)
        dato_row_u.pack(fill="x", pady=(8, 0))
        tk.Label(dato_row_u, text="Umbral S/", bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9)).pack(side="left")
        dato_e_u = tk.Entry(dato_row_u, textvariable=self.var_umbral, width=7, bg=self.c_bg, fg="white",
                       insertbackground="white", font=("Segoe UI", 9.5), justify="center")
        dato_e_u.pack(side="left", padx=(4, 6))
        dato_e_u.bind("<Return>", lambda dato_e: self.aplicar_umbral())
        self.boton(dato_row_u, "Aplicar", self.c_btn_gris, self.aplicar_umbral,
                   "Cambia el umbral en todo el reporte y el gráfico", padx=6, pady=2).pack(side="left", padx=(0, 6))
        self.boton(dato_row_u, "1° < umbral", self.c_btn_azul, self.buscar_menor_umbral_interactivo,
                   "Primer plato del ranking bajo el umbral", padx=6, pady=2).pack(side="left", padx=(0, 4))
        self.boton(dato_row_u, "Todos < umbral", self.c_btn_rosa, self.buscar_todos_menor_umbral,
                   "Recorre todo el ranking y marca los que no llegan", padx=6, pady=2).pack(side="left")

        self.lbl_busqueda_vivo = tk.Label(dato_search_box, text="Listo para buscar en el ranking ordenado.",
                                          font=("Segoe UI", 9), bg=self.c_card, fg=self.c_celeste,
                                          wraplength=450, justify="left")
        self.lbl_busqueda_vivo.pack(anchor="w", pady=(8, 0))

        # ---- pestañas
        self.nb = ttk.Notebook(dato_right)
        self.nb.pack(fill="both", expand=True)
        dato_f1, self.txt_reporte = self.crear_texto(self.nb)
        dato_f2, self.txt_traza = self.crear_texto(self.nb)
        dato_f3, self.txt_stats = self.crear_texto(self.nb)
        self.nb.add(dato_f1, text="📋 Reporte")
        self.nb.add(dato_f2, text="🫧 Paso a paso")
        self.nb.add(dato_f3, text="📈 Estadísticas")
        self.tab_traza = dato_f2

        # ---- controles de animación y copia
        dato_ctrl = tk.Frame(dato_right, bg=self.c_panel, pady=8)
        dato_ctrl.pack(fill="x")
        self.btn_anim = self.boton(dato_ctrl, "▶ Animar burbuja", self.c_btn_morado, self.toggle_animacion,
                                   "Muestra cada comparación sobre el gráfico (con los datos sin ordenar)")
        self.btn_anim.pack(side="left")
        tk.Label(dato_ctrl, text="  Velocidad:", bg=self.c_panel, fg=self.c_texto, font=("Segoe UI", 8)).pack(side="left")
        tk.Scale(dato_ctrl, from_=900, to=80, orient="horizontal", variable=self.var_vel, showvalue=False,
                 length=90, bg=self.c_panel, fg=self.c_texto, troughcolor=self.c_card,
                 highlightthickness=0, bd=0).pack(side="left", padx=(2, 6))
        self.boton(dato_ctrl, "📋 Copiar", self.c_btn_azul, self.copiar_reporte,
                   "Copia el reporte al portapapeles", padx=8).pack(side="right")

    # ------------------------------------------------------------------ atajos
    def configurar_atajos(self):
        self.root.bind("<Control-z>", lambda dato_e: self.deshacer())
        self.root.bind("<Control-s>", lambda dato_e: self.exportar_csv())
        self.root.bind("<Control-r>", lambda dato_e: self.datos_aleatorios())
        self.root.bind("<F5>", lambda dato_e: self.restaurar_ejemplo())
        self.root.bind("<Escape>", lambda dato_e: (self.limpiar_resaltado(), self.limpiar_campos()))

    # ------------------------------------------------------------------ datos / edición
    def push_undo(self):
        self.historial.append([dato_f[:] for dato_f in self.platos_base])
        if len(self.historial) > 50:
            self.historial.pop(0)

    def deshacer(self):
        if not self.historial:
            self.status("ℹ️ No hay nada que deshacer.")
            return
        self.platos_base = self.historial.pop()
        self.resaltados = set()
        self.recalcular_todo()
        self.status("↶ Último cambio revertido.")

    def guardar_plato(self):
        dato_nombre = self.ent_nombre.get().strip()
        if not dato_nombre:
            messagebox.showwarning("Dato faltante", "Escribe el nombre del plato.")
            return
        try:
            dato_precio = float(self.ent_precio.get().replace(",", "."))
            dato_unidades = int(self.ent_unidades.get())
            if dato_precio <= 0 or dato_unidades < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de formato", "Ingresa un precio mayor a 0 y unidades enteras (>= 0).")
            return

        self.push_undo()
        dato_actualizado = False
        for dato_fila in self.platos_base:
            if dato_fila[0].lower() == dato_nombre.lower():
                dato_fila[0], dato_fila[1], dato_fila[2] = dato_nombre, dato_precio, dato_unidades
                dato_actualizado = True
                break
        if not dato_actualizado:
            self.platos_base.append([dato_nombre, dato_precio, dato_unidades])

        self.limpiar_campos()
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"{'✏️ Plato actualizado' if dato_actualizado else '➕ Plato añadido'}: {dato_nombre}")

    def limpiar_campos(self):
        for dato_e in (self.ent_nombre, self.ent_precio, self.ent_unidades):
            dato_e.delete(0, tk.END)

    def nombres_seleccionados(self):
        return [self.tree.item(dato_s, "values")[1] for dato_s in self.tree.selection()]

    def eliminar_seleccionado(self):
        dato_nombres = self.nombres_seleccionados()
        if not dato_nombres:
            messagebox.showinfo("Sin selección", "Selecciona un plato de la tabla para eliminarlo.")
            return
        dato_restantes = [dato_p for dato_p in self.platos_base if dato_p[0] not in dato_nombres]
        if not dato_restantes:
            messagebox.showwarning("Mínimo requerido", "Debe quedar al menos 1 plato en el ranking.")
            return
        if len(dato_nombres) > 1 and not messagebox.askyesno("Confirmar", f"¿Eliminar {len(dato_nombres)} platos?"):
            return
        self.push_undo()
        self.platos_base = dato_restantes
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🗑️ Eliminado(s): {', '.join(dato_nombres)}")

    def restaurar_ejemplo(self):
        self.push_undo()
        self.platos_base = [dato_fila[:] for dato_fila in CONST_PLATOS_INICIALES]
        self.resaltados = set()
        self.var_umbral.set("250")
        self.recalcular_todo()
        self.lbl_busqueda_vivo.config(text="Datos restaurados al ejemplo inicial.")
        self.status("↺ Ejemplo restaurado.")

    def datos_aleatorios(self):
        self.push_undo()
        dato_k = random.randint(6, 9)
        dato_nombres = random.sample(CONST_POOL_PLATOS, dato_k)
        self.platos_base = [
            [n, round(random.randint(16, 80) / 2, 1), random.randint(3, 25)] for n in dato_nombres
        ]
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎲 Se generaron {dato_k} platos al azar.")

    def importar_csv(self):
        dato_ruta = filedialog.askopenfilename(title="Importar platos", filetypes=[("CSV", "*.csv"), ("Todos", "*.*")])
        if not dato_ruta:
            return
        try:
            with open(dato_ruta, newline="", encoding="utf-8-sig") as dato_f:
                dato_muestra = dato_f.read(2048)
                dato_f.seek(0)
                try:
                    dato_dialecto = csv.Sniffer().sniff(dato_muestra, delimiters=",;\t")
                except csv.Error:
                    dato_dialecto = csv.excel
                dato_nuevos = []
                for dato_fila in csv.reader(dato_f, dato_dialecto):
                    if len(dato_fila) < 3:
                        continue
                    try:
                        dato_nuevos.append([dato_fila[0].strip(), float(dato_fila[1].replace(",", ".")), int(float(dato_fila[2]))])
                    except ValueError:
                        continue  # encabezado u fila inválida
            if not dato_nuevos:
                messagebox.showwarning("Importar", "No se encontraron filas válidas (Plato, Precio, Unidades).")
                return
            dato_resp = messagebox.askyesnocancel("Importar", f"Se leyeron {len(dato_nuevos)} platos.\n\n"
                                             "Sí = reemplazar los actuales\nNo = agregarlos a los actuales")
            if dato_resp is None:
                return
            self.push_undo()
            if dato_resp:
                self.platos_base = dato_nuevos
            else:
                dato_existentes = {dato_p[0].lower(): dato_p for dato_p in self.platos_base}
                for n in dato_nuevos:
                    if n[0].lower() in dato_existentes:
                        dato_existentes[n[0].lower()][1:] = n[1:]
                    else:
                        self.platos_base.append(n)
            self.resaltados = set()
            self.recalcular_todo()
            self.status(f"📂 Importados {len(dato_nuevos)} platos desde {dato_ruta.split('/')[-1]}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{err}")

    def exportar_csv(self):
        dato_ruta = filedialog.asksaveasfilename(title="Exportar ranking", defaultextension=".csv",
                                            initialfile="ranking_platos.csv", filetypes=[("CSV", "*.csv")])
        if not dato_ruta:
            return
        try:
            with open(dato_ruta, "w", newline="", encoding="utf-8-sig") as dato_f:
                dato_w = csv.writer(dato_f)
                dato_w.writerow(["Puesto", "Plato", "Precio", "Unidades", "Ingreso"])
                for dato_i, dato_p in enumerate(self.ranking, 1):
                    dato_w.writerow([dato_i, dato_p[0], f"{dato_p[1]:.2f}", dato_p[2], f"{dato_p[3]:.2f}"])
            self.status(f"💾 Ranking exportado: {dato_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def exportar_reporte(self):
        dato_ruta = filedialog.asksaveasfilename(title="Exportar reporte", defaultextension=".txt",
                                            initialfile="reporte_ranking.txt", filetypes=[("Texto", "*.txt")])
        if not dato_ruta:
            return
        try:
            with open(dato_ruta, "w", encoding="utf-8") as dato_f:
                dato_f.write(self.reporte_plano)
            self.status(f"📝 Reporte exportado: {dato_ruta}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def copiar_reporte(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.reporte_plano)
        self.status("📋 Reporte copiado al portapapeles.")

    # ------------------------------------------------------------------ selección / menú contextual
    def on_select_fila(self, dato_event):
        dato_sel = self.tree.selection()
        if not dato_sel:
            return
        dato_nombre = self.tree.item(dato_sel[0], "values")[1]
        for dato_p in self.platos_base:
            if dato_p[0] == dato_nombre:
                self.limpiar_campos()
                self.ent_nombre.insert(0, dato_p[0])
                self.ent_precio.insert(0, str(dato_p[1]))
                self.ent_unidades.insert(0, str(dato_p[2]))
                break

    def doble_clic_fila(self, dato_event):
        dato_item = self.tree.identify_row(dato_event.y)
        if dato_item:
            self.resaltados = {int(dato_item)}
            self.actualizar_tabla()
            self.dibujar_grafico()

    def menu_contextual(self, dato_event):
        dato_item = self.tree.identify_row(dato_event.y)
        if dato_item:
            if dato_item not in self.tree.selection():
                self.tree.selection_set(dato_item)
            self.menu_ctx.tk_popup(dato_event.x_root, dato_event.y_root)

    def ctx_cargar(self):
        self.on_select_fila(None)
        self.ent_nombre.focus_set()

    def ctx_resaltar(self):
        self.resaltados = {int(dato_s) for dato_s in self.tree.selection()}
        self.actualizar_tabla()
        self.dibujar_grafico()

    def ctx_copiar(self):
        dato_nombres = self.nombres_seleccionados()
        if dato_nombres:
            self.root.clipboard_clear()
            self.root.clipboard_append(dato_nombres[0])
            self.status(f"📋 Copiado: {dato_nombres[0]}")

    def limpiar_resaltado(self):
        self.resaltados = set()
        self.actualizar_tabla()
        self.dibujar_grafico()
        self.status("🧹 Resaltado limpiado.")

    # ------------------------------------------------------------------ umbral
    def aplicar_umbral(self):
        try:
            dato_u = float(self.var_umbral.get().replace(",", "."))
            if dato_u < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Umbral inválido", "Ingresa un número mayor o igual a 0.")
            self.var_umbral.set(f"{self.umbral_actual:g}")
            return
        self.umbral_actual = dato_u
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎯 Umbral actualizado a S/ {dato_u:.2f}")

    # ------------------------------------------------------------------ cálculo principal
    def recalcular_todo(self):
        self.detener_animacion(silencioso=True)

        # 1. Ingreso de cada plato: [nombre, precio, unidades, ingreso]
        self.original = [[n, dato_pr, dato_un, round(dato_pr * dato_un, 2)] for n, dato_pr, dato_un in self.platos_base]

        # 2. Burbuja con bandera (2 criterios), guardando los pasos
        self.frames = []
        self.ranking, self.comp, self.inter, self.pas = burbuja_bandera_dos_criterios(self.original, self.frames)

        # 3. Métricas generales
        n = len(self.ranking)
        self.ingreso_total = sum(dato_p[3] for dato_p in self.ranking)
        self.promedio = self.ingreso_total / n
        self.num_sobre_prom = sum(1 for dato_p in self.ranking if dato_p[3] > self.promedio)
        self.unidades_totales = sum(dato_p[2] for dato_p in self.ranking)
        self.mas_vendido = max(self.ranking, key=lambda dato_x: dato_x[2])

        # 4. Búsquedas secuenciales
        dato_u = self.umbral_actual
        self.ejemplo_existente = self.ranking[0][0]
        self.p_ex, self.d_ex, self.pas_ex = busqueda_secuencial_nombre(self.ranking, self.ejemplo_existente)
        self.p_no, _, self.pas_no = busqueda_secuencial_nombre(self.ranking, "Plato Inexistente XYZ")
        self.p_u, self.d_u, self.pas_u = busqueda_secuencial_primer_menor_umbral(self.ranking, dato_u)
        self.lista_u, _ = busqueda_secuencial_todos_menor_umbral(self.ranking, dato_u)

        # 5. Escenarios extra: ya ordenado e invertido
        _, self.comp_ord, self.inter_ord, self.pas_ord = burbuja_bandera_dos_criterios(self.ranking)
        _, self.comp_inv, self.inter_inv, self.pas_inv = burbuja_bandera_dos_criterios(self.ranking[::-1])

        self.actualizar_tabla()
        self.actualizar_reporte()
        self.actualizar_traza()
        self.actualizar_estadisticas()
        self.dibujar_grafico()
        self.status(f"✅ {n} platos | Ingreso total S/ {self.ingreso_total:.2f} | "
                    f"{self.comp} comparaciones, {self.inter} intercambios, {self.pas} pasadas")

    # ------------------------------------------------------------------ tabla
    def actualizar_tabla(self):
        for dato_item in self.tree.get_children():
            self.tree.delete(dato_item)

        dato_filtro = self.var_filtro.get().strip().lower()
        dato_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for dato_idx, dato_p in enumerate(self.ranking, start=1):
            if dato_filtro and dato_filtro not in dato_p[0].lower():
                continue
            dato_dif = dato_p[3] - self.promedio
            dato_txt_dif = f"+S/{dato_dif:.2f}" if dato_dif >= 0 else f"-S/{abs(dato_dif):.2f}"
            dato_pct = dato_p[3] / self.ingreso_total * 100 if self.ingreso_total else 0
            tags = ()
            if dato_idx in self.resaltados:
                tags = ("destacado",)
            elif dato_p[3] < self.umbral_actual:
                tags = ("bajo_umbral",)
            elif dato_idx <= 3:
                tags = ("podio",)

            self.tree.insert(
                "", "end", iid=str(dato_idx),
                values=(f"{dato_medallas.get(dato_idx, '')} #{dato_idx}".strip(), dato_p[0], f"S/ {dato_p[1]:.2f}", dato_p[2],
                        f"S/ {dato_p[3]:.2f}", f"{dato_pct:.1f}%", dato_txt_dif),
                tags=tags)

    # ------------------------------------------------------------------ reporte
    def actualizar_reporte(self):
        n = len(self.ranking)
        dato_u = self.umbral_actual
        dato_R = []

        def h(dato_t):
            dato_R.append(("\n" + dato_t + "\n", "h"))

        def l(dato_t, dato_tag="n"):
            dato_R.append(("   " + dato_t + "\n", dato_tag))

        dato_R.append((f"Reporte generado: {datetime.now():%d/%m/%Y %H:%M:%S}  |  Umbral: S/ {dato_u:.2f}\n", "dim"))

        h("1️⃣ INGRESO POR PLATO (Precio × Unidades)")
        for dato_p in self.ranking:
            l(f"• {dato_p[0]}: S/ {dato_p[1]:.2f} × {dato_p[2]} = S/ {dato_p[3]:.2f}")

        h("2️⃣ RANKING CON BURBUJA CON BANDERA (2 criterios)")
        l("Criterio 1: mayor ingreso (S/) | Criterio 2: más unidades vendidas.", "dim")
        dato_medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for dato_i, dato_p in enumerate(self.ranking, 1):
            l(f"{dato_medallas.get(dato_i, '  ')} #{dato_i}  {dato_p[0]} — S/ {dato_p[3]:.2f} ({dato_p[2]} u)")

        h("3️⃣ RESUMEN DE VENTAS")
        l(f"• Ingreso total: S/ {self.ingreso_total:.2f}")
        l(f"• Ingreso promedio por plato: S/ {self.promedio:.2f}")
        l(f"• Platos que superan el promedio: {self.num_sobre_prom} de {n}")
        l(f"• Unidades totales vendidas: {self.unidades_totales}")
        l(f"• Plato más vendido: {self.mas_vendido[0]} ({self.mas_vendido[2]} unidades)")

        h("4️⃣ BÚSQUEDA SECUENCIAL")
        l(f"• (a) Existe ('{self.d_ex[0]}'): Puesto #{self.p_ex} ({self.pas_ex} comparaciones)", "ok")
        l(f"• (a) No existe ('Plato Inexistente XYZ'): No encontrado ({self.pas_no} comparaciones)", "warn")
        if self.d_u:
            l(f"• (b) 1° con ingreso < S/ {dato_u:.2f}: Puesto #{self.p_u} — {self.d_u[0]} "
              f"(S/ {self.d_u[3]:.2f}, en {self.pas_u} pasos)", "info")
            l(f"• Total de platos bajo el umbral: {len(self.lista_u)} de {n}")
        else:
            l(f"• (b) Ningún plato tiene ingreso < S/ {dato_u:.2f} (revisados {self.pas_u})", "info")

        h("5️⃣ TRABAJO DEL ALGORITMO Y ESCENARIOS EXTRA")
        l(f"• Caso original: {self.comp} comp. | {self.inter} interc. | {self.pas} pasadas")
        l(f"• Ya ordenado:   {self.comp_ord} comp. | {self.inter_ord} interc. | {self.pas_ord} pasadas")
        l(f"• Invertido:     {self.comp_inv} comp. | {self.inter_inv} interc. | {self.pas_inv} pasadas")
        l(f"• Teoría con n = {n}: mejor caso {n - 1} comp.; peor caso {n * (n - 1) // 2} comp.", "dim")

        h("6️⃣ INTERPRETACIÓN DE RESULTADOS")
        dato_lider = self.ranking[0]
        if dato_lider[0] == self.mas_vendido[0]:
            l(f"• {dato_lider[0]} lidera en ingresos y además es el más vendido: precio y demanda se refuerzan.")
        else:
            l(f"• El liderazgo de ingresos no coincide con el más vendido: {dato_lider[0]} lidera con "
              f"S/ {dato_lider[3]:.2f} (precio S/ {dato_lider[1]:.2f}), mientras {self.mas_vendido[0]} vende más "
              f"unidades ({self.mas_vendido[2]}). Un precio mayor puede generar más caja con menos porciones.")
        l(f"• {self.num_sobre_prom} de {n} platos superan el promedio (S/ {self.promedio:.2f}); "
          f"el resto aporta menos de lo esperado.")
        l(f"• La bandera detiene el algoritmo apenas una pasada no hace intercambios: ya ordenado necesita solo "
          f"{self.comp_ord} comparaciones y {self.inter_ord} intercambios, mientras que invertido exige "
          f"{self.comp_inv} comparaciones y {self.inter_inv} intercambios.")
        if self.d_u:
            l(f"• La búsqueda secuencial recorre desde el puesto #1; como el ranking está ordenado, el primer "
              f"plato bajo S/ {dato_u:.2f} marca el 'corte': desde el puesto #{self.p_u} todos quedan por debajo.")
        else:
            l(f"• Todos los platos alcanzan S/ {dato_u:.2f}: la búsqueda recorrió los {n} elementos sin hallar corte.")

        self.escribir(self.txt_reporte, dato_R)
        self.reporte_plano = "".join(dato_t for dato_t, _ in dato_R)

    # ------------------------------------------------------------------ paso a paso
    def actualizar_traza(self):
        dato_R = [("Burbuja con bandera sobre los datos en el orden en que fueron ingresados.\n"
              "Se compara (ingreso, unidades) del par j y j+1; si el de la izquierda es MENOR, se intercambian.\n", "dim")]
        dato_pasadas = {}
        for dato_arr, dato_j, dato_cambio, dato_pas in self.frames[1:]:
            dato_pasadas.setdefault(dato_pas, []).append((dato_arr, dato_j, dato_cambio))

        for dato_pas, dato_eventos in dato_pasadas.items():
            dato_R.append((f"\nPASADA {dato_pas}\n", "h"))
            dato_hubo = False
            for dato_arr, dato_j, dato_cambio in dato_eventos:
                dato_a, dato_b = (dato_arr[dato_j + 1], dato_arr[dato_j]) if dato_cambio else (dato_arr[dato_j], dato_arr[dato_j + 1])  # estado ANTES de comparar
                dato_txt = (f"   j={dato_j}: {dato_a[0]} (S/{dato_a[3]:.0f}, {dato_a[2]}u)  vs  {dato_b[0]} (S/{dato_b[3]:.0f}, {dato_b[2]}u)  → "
                       f"{'INTERCAMBIA' if dato_cambio else 'no cambia'}\n")
                dato_R.append((dato_txt, "warn" if dato_cambio else "n"))
                dato_hubo = dato_hubo or dato_cambio
            if dato_hubo:
                dato_R.append(("   🚩 bandera = VERDADERA → continúa otra pasada\n", "info"))
            else:
                dato_R.append(("   🏁 bandera = FALSA (sin intercambios) → el algoritmo se detiene\n", "ok"))
            dato_R.append(("   Orden: " + " > ".join(dato_p[0] for dato_p in dato_eventos[-1][0]) + "\n", "dim"))

        dato_R.append((f"\nTOTAL: {self.comp} comparaciones | {self.inter} intercambios | {self.pas} pasadas\n", "h"))
        self.escribir(self.txt_traza, dato_R)

    # ------------------------------------------------------------------ estadísticas
    def actualizar_estadisticas(self):
        n = len(self.ranking)
        dato_ingresos = [dato_p[3] for dato_p in self.ranking]
        dato_mediana = statistics.median(dato_ingresos)
        dato_desv = statistics.pstdev(dato_ingresos) if n > 1 else 0.0
        dato_cv = dato_desv / self.promedio * 100 if self.promedio else 0
        dato_precio_prom = sum(dato_p[1] for dato_p in self.ranking) / n
        dato_ticket = self.ingreso_total / self.unidades_totales if self.unidades_totales else 0
        dato_mayor, dato_menor = self.ranking[0], self.ranking[-1]

        dato_acum, dato_k80 = 0.0, 0
        for dato_p in self.ranking:
            dato_acum += dato_p[3]
            dato_k80 += 1
            if self.ingreso_total and dato_acum >= 0.8 * self.ingreso_total:
                break
        dato_top3 = sum(dato_p[3] for dato_p in self.ranking[:3])
        dato_pct3 = dato_top3 / self.ingreso_total * 100 if self.ingreso_total else 0
        dato_menos_vendido = min(self.ranking, key=lambda dato_x: dato_x[2])

        dato_R = [("📈 ESTADÍSTICAS DEL MENÚ\n", "h"),
             (f"\n• Platos en el ranking: {n}\n"
              f"• Mayor ingreso: {dato_mayor[0]} (S/ {dato_mayor[3]:.2f})\n"
              f"• Menor ingreso: {dato_menor[0]} (S/ {dato_menor[3]:.2f})\n"
              f"• Rango de ingresos: S/ {dato_mayor[3] - dato_menor[3]:.2f}\n"
              f"• Mediana de ingresos: S/ {dato_mediana:.2f}\n"
              f"• Desviación estándar: S/ {dato_desv:.2f}  (coef. de variación {dato_cv:.1f}%)\n", "n"),
             ("\n💰 PRECIOS Y VENTAS\n", "h"),
             (f"\n• Precio promedio (simple): S/ {dato_precio_prom:.2f}\n"
              f"• Precio promedio ponderado por unidad vendida: S/ {dato_ticket:.2f}\n"
              f"• Unidades promedio por plato: {self.unidades_totales / n:.1f}\n"
              f"• Menos vendido: {dato_menos_vendido[0]} ({dato_menos_vendido[2]} u)\n", "n"),
             ("\n🎯 CONCENTRACIÓN (Pareto)\n", "h"),
             (f"\n• El Top 3 aporta el {dato_pct3:.1f}% del ingreso total.\n"
              f"• Se necesitan {dato_k80} de {n} platos para alcanzar el 80% del ingreso.\n", "n"),
             (f"\n• Platos bajo el umbral (S/ {self.umbral_actual:.2f}): {len(self.lista_u)} de {n}\n", "info")]
        self.escribir(self.txt_stats, dato_R)

    # ------------------------------------------------------------------ gráfico
    def dibujar_grafico(self):
        dato_c = self.canvas
        dato_c.delete("all")
        self.barras = []
        dato_w, h = dato_c.winfo_width(), dato_c.winfo_height()
        dato_data = self.anim_data if self.anim_data is not None else self.ranking
        if dato_w < 150 or h < 110 or not dato_data:
            return

        dato_idx = 3 if self.var_metrica.get() == "ingreso" else 2
        dato_simb = "S/" if dato_idx == 3 else ""
        dato_vals = [dato_p[dato_idx] for dato_p in dato_data]
        dato_prom = sum(dato_vals) / len(dato_vals)
        dato_u = self.umbral_actual
        dato_max_val = max(max(dato_vals), dato_prom, dato_u if dato_idx == 3 else 0, 1.0)

        dato_ml, dato_mr, dato_ms, dato_mi = 52, 20, 26, 46
        dato_aw = max(dato_w - dato_ml - dato_mr, 60)
        dato_ah = max(h - dato_ms - dato_mi, 40)
        dato_y_base = dato_ms + dato_ah

        # Cuadrícula y eje Y
        for dato_k in range(5):
            dato_v = dato_max_val * dato_k / 4
            dato_y = dato_y_base - (dato_v / dato_max_val) * dato_ah
            dato_c.create_line(dato_ml, dato_y, dato_w - dato_mr, dato_y, fill="#2E2766")
            dato_c.create_text(dato_ml - 6, dato_y, text=f"{dato_v:.0f}", anchor="e", fill="#8B8FC7", font=("Segoe UI", 8))

        dato_titulo = "Ingreso por plato (S/)" if dato_idx == 3 else "Unidades vendidas"
        if self.animando:
            dato_titulo += "  •  ANIMACIÓN (orden de ingreso → ordenado)"
        dato_c.create_text(dato_ml, 10, text=dato_titulo, anchor="w", fill=self.c_lavanda, font=("Segoe UI", 8.5, "bold"))

        # Línea de promedio
        dato_y_prom = dato_y_base - (dato_prom / dato_max_val) * dato_ah
        dato_c.create_line(dato_ml - 5, dato_y_prom, dato_w - dato_mr, dato_y_prom, fill="#F472B6", dash=(5, 4), width=1.8)
        dato_c.create_text(dato_w - dato_mr - 4, dato_y_prom - 9, text=f"Prom: {dato_simb}{dato_prom:.0f}", anchor="e",
                      fill="#F9A8D4", font=("Segoe UI", 8, "bold"))

        # Línea de umbral (solo ingreso)
        if dato_idx == 3:
            dato_y_u = dato_y_base - (dato_u / dato_max_val) * dato_ah
            dato_c.create_line(dato_ml - 5, dato_y_u, dato_w - dato_mr, dato_y_u, fill="#7DD3FC", dash=(2, 3), width=1.5)
            dato_c.create_text(dato_ml + 4, dato_y_u - 9, text=f"Umbral: S/{dato_u:.0f}", anchor="w",
                          fill="#7DD3FC", font=("Segoe UI", 8, "bold"))

        n = len(dato_data)
        dato_hueco = dato_aw / n
        dato_ancho = max(min(dato_hueco * 0.62, 68), 16)
        for dato_i, dato_p in enumerate(dato_data):
            dato_cx = dato_ml + dato_i * dato_hueco + dato_hueco / 2
            dato_x0, dato_x1 = dato_cx - dato_ancho / 2, dato_cx + dato_ancho / 2
            dato_alto = (dato_p[dato_idx] / dato_max_val) * dato_ah
            dato_y0 = dato_y_base - dato_alto

            if self.animando and self.anim_hl and self.anim_hl[0] is not None and dato_i in (self.anim_hl[0], self.anim_hl[0] + 1):
                dato_fill_c, dato_out_c = ("#F472B6", "#FDF2F8") if self.anim_hl[1] else ("#38BDF8", "#E0F2FE")
            elif not self.animando and (dato_i + 1) in self.resaltados:
                dato_fill_c, dato_out_c = "#A855F7", "#FEF08A"
            elif dato_idx == 3 and dato_p[3] < dato_u:
                dato_fill_c, dato_out_c = "#7C3AED", "#DDD6FE"
            else:
                dato_fill_c, dato_out_c = "#3B82F6", "#BFDBFE"

            dato_c.create_rectangle(dato_x0, dato_y0, dato_x1, dato_y_base, fill=dato_fill_c, outline=dato_out_c, width=1.5)
            dato_c.create_text(dato_cx, dato_y0 - 10, text=f"{dato_simb}{dato_p[dato_idx]:.0f}", fill="white", font=("Segoe UI", 8.5, "bold"))
            dato_etiqueta = dato_p[0] if len(dato_p[0]) <= 10 else dato_p[0][:9] + "…"
            dato_c.create_text(dato_cx, dato_y_base + 13, text=dato_etiqueta, fill=self.c_lavanda, font=("Segoe UI", 8.5))
            if not self.animando:
                dato_med = {0: "🥇", 1: "🥈", 2: "🥉"}.get(dato_i, f"#{dato_i + 1}")
                dato_c.create_text(dato_cx, dato_y_base + 30, text=dato_med, fill="#FDE68A", font=("Segoe UI", 9))
            self.barras.append((dato_x0, dato_x1, dato_i))

    def click_grafico(self, dato_event):
        if self.animando or self.anim_data is not None:
            return
        for dato_x0, dato_x1, dato_i in self.barras:
            if dato_x0 <= dato_event.x <= dato_x1:
                dato_p = self.ranking[dato_i]
                self.resaltados = {dato_i + 1}
                self.actualizar_tabla()
                self.dibujar_grafico()
                self.status(f"⭐ #{dato_i + 1} {dato_p[0]} — S/ {dato_p[3]:.2f} ({dato_p[2]} unidades)")
                return

    # ------------------------------------------------------------------ animación
    def toggle_animacion(self):
        if self.animando:
            self.detener_animacion()
            return
        if len(self.frames) < 2:
            self.status("ℹ️ Se necesitan al menos 2 platos para animar.")
            return
        self.resaltados = set()
        self.actualizar_tabla()
        self.animando = True
        self.anim_i = 0
        self.btn_anim.config(text="⏹ Detener animación")
        self.nb.select(self.tab_traza)
        self.paso_animacion()

    def paso_animacion(self):
        if not self.animando:
            return
        if self.anim_i >= len(self.frames):
            self.detener_animacion()
            self.status("🎉 Animación completada: el ranking quedó ordenado.")
            return
        dato_arr, dato_j, dato_cambio, dato_pas = self.frames[self.anim_i]
        self.anim_data = dato_arr
        self.anim_hl = (dato_j, dato_cambio)
        self.dibujar_grafico()
        if dato_j is None:
            self.status("▶ Datos en el orden original (sin ordenar)…")
        else:
            dato_a, dato_b = dato_arr[dato_j], dato_arr[dato_j + 1]
            self.status(f"🫧 Pasada {dato_pas}, j={dato_j}: comparando {dato_arr[dato_j][0]} y {dato_arr[dato_j + 1][0]} → "
                        f"{'INTERCAMBIO' if dato_cambio else 'sin cambio'}")
        self.anim_i += 1
        self.anim_job = self.root.after(self.var_vel.get(), self.paso_animacion)

    def detener_animacion(self, silencioso=False):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        dato_was = self.animando
        self.animando = False
        self.anim_data = None
        self.anim_hl = None
        self.btn_anim.config(text="▶ Animar burbuja")
        if dato_was and not silencioso:
            self.dibujar_grafico()
            self.status("⏹ Animación detenida.")

    # ------------------------------------------------------------------ búsquedas interactivas
    def buscar_plato_interactivo(self):
        dato_nombre = self.ent_buscar.get().strip()
        if not dato_nombre:
            messagebox.showinfo("Búsqueda", "Escribe un nombre de plato para buscar.")
            return
        dato_puesto, dato_plato, dato_pasos = busqueda_secuencial_nombre(self.ranking, dato_nombre)
        if dato_puesto is not None:
            self.resaltados = {dato_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"✅ '{dato_plato[0]}' está en el Puesto #{dato_puesto} (Ingreso: S/ {dato_plato[3]:.2f}, {dato_pasos} pasos).")
        else:
            self.resaltados = set()
            dato_sugeridos = difflib.get_close_matches(dato_nombre, [dato_p[0] for dato_p in self.ranking], n=2, cutoff=0.5)
            dato_extra = f" ¿Quisiste decir: {' o '.join(dato_sugeridos)}?" if dato_sugeridos else ""
            self.lbl_busqueda_vivo.config(
                text=f"❌ '{dato_nombre}' no existe en el ranking ({dato_pasos} pasos secuenciales).{dato_extra}")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if dato_puesto is not None and self.tree.exists(str(dato_puesto)):
            self.tree.see(str(dato_puesto))

    def buscar_menor_umbral_interactivo(self):
        self.aplicar_umbral_silencioso()
        dato_u = self.umbral_actual
        dato_puesto, dato_plato, dato_pasos = busqueda_secuencial_primer_menor_umbral(self.ranking, dato_u)
        if dato_puesto is not None:
            self.resaltados = {dato_puesto}
            self.lbl_busqueda_vivo.config(
                text=f"🎯 1° < S/{dato_u:.0f}: Puesto #{dato_puesto} — {dato_plato[0]} (S/ {dato_plato[3]:.2f}, en {dato_pasos} pasos).")
        else:
            self.resaltados = set()
            self.lbl_busqueda_vivo.config(text=f"ℹ️ Todos los platos tienen ingreso ≥ S/ {dato_u:.2f} ({dato_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if dato_puesto is not None and self.tree.exists(str(dato_puesto)):
            self.tree.see(str(dato_puesto))

    def buscar_todos_menor_umbral(self):
        self.aplicar_umbral_silencioso()
        dato_u = self.umbral_actual
        dato_lista, dato_pasos = busqueda_secuencial_todos_menor_umbral(self.ranking, dato_u)
        self.resaltados = {dato_pu for dato_pu, _ in dato_lista}
        if dato_lista:
            dato_nombres = ", ".join(f"#{dato_pu} {dato_p[0]}" for dato_pu, dato_p in dato_lista)
            self.lbl_busqueda_vivo.config(text=f"📉 {len(dato_lista)} plato(s) < S/{dato_u:.0f} ({dato_pasos} pasos): {dato_nombres}")
        else:
            self.lbl_busqueda_vivo.config(text=f"✅ Ningún plato está por debajo de S/ {dato_u:.2f} ({dato_pasos} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()

    def aplicar_umbral_silencioso(self):
        """Si el usuario cambió el umbral sin pulsar 'Aplicar', lo toma antes de buscar."""
        try:
            dato_u = float(self.var_umbral.get().replace(",", "."))
            if dato_u >= 0 and dato_u != self.umbral_actual:
                self.umbral_actual = dato_u
                self.recalcular_todo()
        except ValueError:
            self.var_umbral.set(f"{self.umbral_actual:g}")


if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = AppRankingPlatosDinamico(dato_root)
    dato_root.mainloop()
