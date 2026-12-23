import tkinter as tk
from tkinter import messagebox, ttk


CONST_PALETA_NODOS = {
    "base": ("#E7F8F1", "#3E9E7E"),       # Menta pastel para caso base (n < 10)
    "interna": ("#F3E8FF", "#9E78C9"),    # Lavanda pastel para S(n / 10)
    "externa": ("#FFE4EC", "#D96B94"),    # Rosa pastel para S(interno + residuo)
    "raiz": ("#FFF0D9", "#D49B42"),       # Durazno pastel para llamada inicial
}


def generar_traza_s(dato_n):
    """
    Genera los pasos de la prueba de escritorio y los nodos visuales para S(n):
      - Si n < 10: devuelve n
      - Si n >= 10: evalúa S(S(n / 10) + (n % 10))
    """
    dato_pasos = []
    dato_nodos = []
    dato_contador_paso = [0]

    def recorrer(dato_valor_n, nivel=0, padre_id=None, rol="raiz", origen_suma=""):
        dato_contador_paso[0] += 1
        dato_num_paso = dato_contador_paso[0]
        dato_nodo_id = len(dato_nodos)

        dato_llamada_str = f"S({dato_valor_n})"
        if origen_suma:
            dato_llamada_str += f" <- {origen_suma}"

        dato_nodo = {
            "id": dato_nodo_id,
            "n": dato_valor_n,
            "paso_aparicion": dato_num_paso,
            "nivel": nivel,
            "padre": padre_id,
            "hijos": [],  # lista de (etiqueta_rama, id_hijo)
            "rol": "base" if dato_valor_n < 10 else rol,
            "resultado": None,
            "estado": "pendiente",  # pendiente | activo | resuelto
            "x": 0.0,
            "y": 0.0,
        }
        dato_nodos.append(dato_nodo)

        if padre_id is not None:
            dato_nodos[padre_id]["hijos"].append((origen_suma if origen_suma else "n / 10", dato_nodo_id))

        if dato_valor_n < 10:
            dato_nodo["resultado"] = dato_valor_n
            dato_pasos.append({
                "paso": dato_num_paso,
                "nodo_id": dato_nodo_id,
                "llamada": dato_llamada_str,
                "menor_10": "Sí",
                "div_10": "—",
                "mod_10": "—",
                "que_hace": f"Devuelve {dato_valor_n}",
                "explicacion": f"Como {dato_valor_n} < 10, se cumple el caso base y S({dato_valor_n}) devuelve {dato_valor_n}.",
                "resultado": str(dato_valor_n),
                "tipo": "base",
            })
            return dato_valor_n, dato_nodo_id

        dato_cociente = dato_valor_n // 10
        dato_residuo = dato_valor_n % 10
        dato_que_hace = f"S(S({dato_cociente}) + {dato_residuo}) -> primero se resuelve lo de adentro: S({dato_cociente})"

        dato_pasos.append({
            "paso": dato_num_paso,
            "nodo_id": dato_nodo_id,
            "llamada": dato_llamada_str,
            "menor_10": "No",
            "div_10": str(dato_cociente),
            "mod_10": str(dato_residuo),
            "que_hace": dato_que_hace,
            "explicacion": (
                f"En S({dato_valor_n}): {dato_valor_n} / 10 = {dato_cociente} y {dato_valor_n} % 10 = {dato_residuo}. "
                f"Primero se evalúa la llamada interna S({dato_cociente})."
            ),
            "resultado": "Esperar",
            "tipo": "call",
        })

        # 1) Resolver llamada recursiva interna S(n / 10)
        dato_val_interno, _ = recorrer(dato_cociente, nivel + 1, dato_nodo_id, rol="interna", origen_suma="")

        # 2) Resolver llamada externa S(val_interno + residuo)
        dato_suma_externa = dato_val_interno + dato_residuo
        dato_etiqueta = f"{dato_val_interno} + {dato_residuo}"
        dato_val_final, _ = recorrer(dato_suma_externa, nivel + 1, dato_nodo_id, rol="externa", origen_suma=dato_etiqueta)

        dato_nodo["resultado"] = dato_val_final
        return dato_val_final, dato_nodo_id

    dato_resultado_total, _ = recorrer(dato_n, nivel=0, padre_id=None, rol="raiz", origen_suma="")
    return dato_resultado_total, dato_pasos, dato_nodos


def calcular_layout_ordenado(dato_nodos, dato_sep_h=150, dato_alto_nivel=128, dato_margen_x=90, dato_margen_top=70):
    """
    Ordena los nodos sin encimarse: coloca hojas en orden con separación amplia
    y centra cada nodo padre entre sus hijos.
    """
    if not dato_nodos:
        return 820, 460

    dato_hoja_idx = [0]

    def asignar_x(dato_idx):
        dato_nd = dato_nodos[dato_idx]
        dato_hijos_ids = [dato_h_id for _, dato_h_id in dato_nd["hijos"]]

        if not dato_hijos_ids:
            dato_nd["x"] = dato_hoja_idx[0] * dato_sep_h
            dato_hoja_idx[0] += 1
            return

        for dato_h_id in dato_hijos_ids:
            asignar_x(dato_h_id)

        dato_nd["x"] = sum(dato_nodos[dato_h_id]["x"] for dato_h_id in dato_hijos_ids) / len(dato_hijos_ids)

    asignar_x(0)

    dato_niveles = sorted(set(dato_nd["nivel"] for dato_nd in dato_nodos))
    for dato_niv in dato_niveles:
        dato_en_niv = sorted([dato_nd for dato_nd in dato_nodos if dato_nd["nivel"] == dato_niv], key=lambda dato_d: dato_d["x"])
        for dato_i in range(1, len(dato_en_niv)):
            if dato_en_niv[dato_i]["x"] - dato_en_niv[dato_i - 1]["x"] < dato_sep_h:
                dato_en_niv[dato_i]["x"] = dato_en_niv[dato_i - 1]["x"] + dato_sep_h

    for dato_niv in reversed(dato_niveles):
        for dato_nd in dato_nodos:
            if dato_nd["nivel"] == dato_niv and dato_nd["hijos"]:
                dato_hijos_ids = [dato_h_id for _, dato_h_id in dato_nd["hijos"]]
                dato_nd["x"] = sum(dato_nodos[dato_h_id]["x"] for dato_h_id in dato_hijos_ids) / len(dato_hijos_ids)

    for dato_niv in dato_niveles:
        dato_en_niv = sorted([dato_nd for dato_nd in dato_nodos if dato_nd["nivel"] == dato_niv], key=lambda dato_d: dato_d["x"])
        for dato_i in range(1, len(dato_en_niv)):
            if dato_en_niv[dato_i]["x"] - dato_en_niv[dato_i - 1]["x"] < dato_sep_h:
                dato_en_niv[dato_i]["x"] = dato_en_niv[dato_i - 1]["x"] + dato_sep_h

    dato_min_x = min(dato_nd["x"] for dato_nd in dato_nodos)
    for dato_nd in dato_nodos:
        dato_nd["x"] = dato_nd["x"] - dato_min_x + dato_margen_x
        dato_nd["y"] = dato_margen_top + dato_nd["nivel"] * dato_alto_nivel

    dato_max_x = max(dato_nd["x"] for dato_nd in dato_nodos)
    dato_max_y = max(dato_nd["y"] for dato_nd in dato_nodos)

    return int(dato_max_x + dato_margen_x + 40), int(dato_max_y + 95)


class AppRecursionAnidadaS:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("✨ Recursión Anidada S(n) — Prueba de Escritorio Interactiva")
        self.root.geometry("1320x800")
        self.root.minsize(1040, 660)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#C84B7E"
        self.accent_dark = "#7D1E48"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.pasos = []
        self.nodos = []
        self.ancho_arbol = 820
        self.alto_arbol = 460
        self.indice_paso = -1
        self.auto_job = None

        # Zoom y desplazamiento con mouse
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last = None

        self._configurar_estilos()
        self._construir_ui()
        self.cargar_numero(789)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Rosa.TButton",
            background=self.accent,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0,
        )
        style.map("Rosa.TButton", background=[("active", self.accent_dark)])

        style.configure(
            "Suave.TButton",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6),
            borderwidth=1,
            relief="solid",
        )
        style.map("Suave.TButton", background=[("active", "#F8CFE0")])

        style.configure(
            "Traza.Treeview",
            background="#FFFFFF",
            foreground=self.text_main,
            fieldbackground="#FFFFFF",
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background="#B97A95",
            foreground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        # Encabezado
        dato_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        dato_header.pack(fill="x")

        tk.Label(
            dato_header,
            text="🌷 Recursión Anidada S(n) — Prueba de Escritorio Detallada",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            dato_header,
            text="Resultado S(789) = —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        # Barra de controles
        dato_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        dato_controls.pack(fill="x")

        tk.Label(
            dato_controls,
            text="Número n:",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="789")
        dato_entry_n = tk.Entry(
            dato_controls,
            textvariable=self.var_n,
            width=9,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
            highlightbackground="#E6B8CA",
            highlightthickness=1,
        )
        dato_entry_n.pack(side="left", padx=(6, 8))
        dato_entry_n.bind("<Return>", lambda _e: self.on_calcular())

        ttk.Button(dato_controls, text="Calcular", style="Rosa.TButton", command=self.on_calcular).pack(side="left", padx=3)
        ttk.Button(dato_controls, text="Ejemplo 789", style="Suave.TButton", command=lambda: self.cargar_numero(789)).pack(side="left", padx=3)
        ttk.Button(dato_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=3)
        ttk.Button(dato_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=3)
        self.btn_auto = ttk.Button(dato_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=3)
        ttk.Button(dato_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=3)
        self.btn_zoom = ttk.Button(dato_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista)
        self.btn_zoom.pack(side="left", padx=(8, 3))

        self.lbl_paso = tk.Label(
            dato_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        # Cuerpo principal dividido
        dato_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        dato_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        # Izquierda: Diagrama visual de llamadas anidadas
        dato_left_card = tk.Frame(dato_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        dato_body.add(dato_left_card, stretch="always", minsize=460)

        dato_top_left = tk.Frame(dato_left_card, bg=self.bg_card, padx=12, pady=8)
        dato_top_left.pack(fill="x")

        tk.Label(
            dato_top_left,
            text="🌸 Flujo Visual de Llamadas Anidadas (Arrastra · Zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        dato_leyenda = tk.Frame(dato_top_left, bg=self.bg_card)
        dato_leyenda.pack(side="right")
        self._badge(dato_leyenda, "raiz", "Inicial")
        self._badge(dato_leyenda, "interna", "Interna")
        self._badge(dato_leyenda, "externa", "Externa")
        self._badge(dato_leyenda, "base", "Base (<10)")

        dato_canvas_wrap = tk.Frame(dato_left_card, bg=self.bg_card)
        dato_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(dato_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        dato_scroll_x = ttk.Scrollbar(dato_canvas_wrap, orient="horizontal", command=self._scroll_x)
        dato_scroll_y = ttk.Scrollbar(dato_canvas_wrap, orient="vertical", command=self._scroll_y)
        self.canvas.configure(xscrollcommand=dato_scroll_x.set, yscrollcommand=dato_scroll_y.set)

        dato_scroll_y.pack(side="right", fill="y")
        dato_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_diagrama())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda dato_e: self._aplicar_zoom(1.12, dato_e.x, dato_e.y))
        self.canvas.bind("<Button-5>", lambda dato_e: self._aplicar_zoom(1 / 1.12, dato_e.x, dato_e.y))
        self.canvas.bind("<ButtonPress-1>", self._drag_start)
        self.canvas.bind("<B1-Motion>", self._drag_move)
        self.canvas.bind("<ButtonRelease-1>", self._drag_end)

        self.lbl_explicacion = tk.Label(
            dato_left_card,
            text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        # Derecha: Regla matemática + Tabla de prueba de escritorio
        dato_right_panel = tk.Frame(dato_body, bg=self.bg_main)
        dato_body.add(dato_right_panel, stretch="never", minsize=560)

        dato_regla_card = tk.Frame(
            dato_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        dato_regla_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            dato_regla_card,
            text="Definición recursiva anidada S(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            dato_regla_card,
            text="• S(n) = n                 si n < 10\n• S(n) = S(S(n / 10) + (n % 10))   si n ≥ 10",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        dato_tabla_card = tk.Frame(dato_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        dato_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            dato_tabla_card,
            text="📋 Prueba de Escritorio (Paso a Paso)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        dato_cols = ("paso", "llamada", "menor_10", "div_10", "mod_10", "que_hace", "resultado")
        self.tree = ttk.Treeview(dato_tabla_card, columns=dato_cols, show="headings", style="Traza.Treeview")

        dato_encabezados = {
            "paso": ("Paso", 46, "center"),
            "llamada": ("Llamada", 118, "center"),
            "menor_10": ("¿n < 10?", 68, "center"),
            "div_10": ("n / 10", 60, "center"),
            "mod_10": ("n % 10", 60, "center"),
            "que_hace": ("¿Qué hace?", 255, "w"),
            "resultado": ("Resultado", 76, "center"),
        }

        for dato_col, (dato_texto, dato_ancho, dato_ancla) in dato_encabezados.items():
            self.tree.heading(dato_col, text=dato_texto)
            self.tree.column(dato_col, width=dato_ancho, anchor=dato_ancla)

        dato_tree_scroll = ttk.Scrollbar(dato_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=dato_tree_scroll.set)
        dato_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _badge(self, dato_parent, rol, dato_texto):
        fill, dato_border = CONST_PALETA_NODOS[rol]
        dato_item = tk.Frame(dato_parent, bg=self.bg_card)
        dato_item.pack(side="left", padx=4)
        dato_c = tk.Canvas(dato_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        dato_c.pack(side="left", padx=(0, 2))
        dato_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=dato_border, width=1.5)
        tk.Label(dato_item, text=dato_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def on_calcular(self):
        self._detener_auto()
        dato_texto = self.var_n.get().strip()
        try:
            dato_n = int(dato_texto)
        except ValueError:
            messagebox.showwarning("Entrada inválida", "Ingresa un número entero positivo (por ejemplo, 789).")
            return

        if dato_n < 0:
            messagebox.showwarning("Número negativo", "Ingresa un número entero mayor o igual a 0.")
            return

        self.cargar_numero(dato_n)

    def cargar_numero(self, dato_n):
        self.var_n.set(str(dato_n))
        self.pan_x = 0.0
        self.pan_y = 0.0
        dato_resultado_final, self.pasos, self.nodos = generar_traza_s(dato_n)
        self.ancho_arbol, self.alto_arbol = calcular_layout_ordenado(self.nodos)
        self.lbl_resultado.config(text=f"Resultado S({dato_n}) = {dato_resultado_final}")

        for dato_fila in self.tree.get_children():
            self.tree.delete(dato_fila)

        for dato_p in self.pasos:
            self.tree.insert(
                "",
                "end",
                iid=str(dato_p["paso"]),
                values=(
                    dato_p["paso"],
                    dato_p["llamada"],
                    dato_p["menor_10"],
                    dato_p["div_10"],
                    dato_p["mod_10"],
                    dato_p["que_hace"],
                    dato_p["resultado"],
                ),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _actualizar_vista(self):
        for dato_nd in self.nodos:
            dato_nd["estado"] = "pendiente"

        dato_nodo_actual_id = None
        for dato_i in range(self.indice_paso + 1):
            dato_ev = self.pasos[dato_i]
            dato_nd = self.nodos[dato_ev["nodo_id"]]
            dato_nodo_actual_id = dato_nd["id"]
            if dato_ev["tipo"] == "base":
                dato_nd["estado"] = "resuelto"
            elif dato_nd["estado"] != "resuelto":
                dato_nd["estado"] = "activo"

        dato_total_pasos = len(self.pasos)
        self.lbl_paso.config(text=f"Paso {self.indice_paso + 1} / {dato_total_pasos}")

        if 0 <= self.indice_paso < dato_total_pasos:
            dato_ev_actual = self.pasos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {dato_ev_actual['paso']}: {dato_ev_actual['explicacion']}")
            iid = str(dato_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_diagrama(dato_nodo_actual_id)

    def _dibujar_caja(self, dato_x, dato_y, dato_w, dato_h, fill, outline, width):
        dato_r = max(4.0, 10.0 * self.zoom)
        dato_x0, dato_y0, dato_x1, dato_y1 = dato_x - dato_w / 2, dato_y - dato_h / 2, dato_x + dato_w / 2, dato_y + dato_h / 2
        dato_pts = [
            dato_x0 + dato_r, dato_y0, dato_x1 - dato_r, dato_y0, dato_x1, dato_y0, dato_x1, dato_y0 + dato_r,
            dato_x1, dato_y1 - dato_r, dato_x1, dato_y1, dato_x1 - dato_r, dato_y1, dato_x0 + dato_r, dato_y1,
            dato_x0, dato_y1, dato_x0, dato_y1 - dato_r, dato_x0, dato_y0 + dato_r, dato_x0, dato_y0,
        ]
        self.canvas.create_polygon(dato_pts, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_diagrama(self, dato_id_enfocado=None):
        self.canvas.delete("all")
        if not self.nodos:
            return

        if dato_id_enfocado is None and 0 <= self.indice_paso < len(self.pasos):
            dato_id_enfocado = self.pasos[self.indice_paso]["nodo_id"]

        dato_z = self.zoom
        dato_cw = max(1.0, float(self.canvas.winfo_width()))
        dato_ch = max(1.0, float(self.canvas.winfo_height()))
        dato_ancho_esc = self.ancho_arbol * dato_z
        dato_alto_esc = self.alto_arbol * dato_z

        dato_base_x = max(0.0, (dato_cw - dato_ancho_esc) / 2.0)
        dato_ox = dato_base_x + self.pan_x
        dato_oy = self.pan_y

        dato_caja_w, dato_caja_h = 92 * dato_z, 48 * dato_z
        dato_f_titulo = max(7, int(round(9 * dato_z)))
        dato_f_sub = max(6, int(round(8 * dato_z)))
        dato_f_rama = max(6, int(round(8 * dato_z)))

        # Líneas de conexión y etiquetas de rama
        for dato_nd in self.nodos:
            dato_px, dato_py = dato_nd["x"] * dato_z + dato_ox, dato_nd["y"] * dato_z + dato_oy
            for dato_etiqueta, dato_h_id in dato_nd["hijos"]:
                dato_hijo = self.nodos[dato_h_id]
                dato_hx, dato_hy = dato_hijo["x"] * dato_z + dato_ox, dato_hijo["y"] * dato_z + dato_oy
                dato_activa = dato_hijo["estado"] != "pendiente"
                _, dato_b_hijo = CONST_PALETA_NODOS.get(dato_hijo["rol"], ("#FDE8EF", "#C84B7E"))
                dato_color_lin = dato_b_hijo if dato_activa else "#E8C8D5"
                dato_grosor = max(1.0, (2.4 if dato_activa else 1.4) * dato_z)

                dato_y_ini = dato_py + dato_caja_h / 2
                dato_y_fin = dato_hy - dato_caja_h / 2
                self.canvas.create_line(dato_px, dato_y_ini, dato_hx, dato_y_fin, fill=dato_color_lin, width=dato_grosor)

                dato_mx = (dato_px + dato_hx) / 2.0
                dato_my = (dato_y_ini + dato_y_fin) / 2.0
                self.canvas.create_text(
                    dato_mx,
                    dato_my,
                    text=dato_etiqueta,
                    fill=self.accent_dark if dato_activa else "#B58BA0",
                    font=("Segoe UI", dato_f_rama, "bold"),
                )

        # Nodos
        for dato_nd in self.nodos:
            dato_x, dato_y = dato_nd["x"] * dato_z + dato_ox, dato_nd["y"] * dato_z + dato_oy
            dato_fill_c, dato_outline_c = CONST_PALETA_NODOS.get(dato_nd["rol"], ("#FDE8EF", "#C84B7E"))
            if dato_nd["estado"] == "pendiente":
                dato_fill_c = "#FFFDFE"
            dato_grosor = max(2.0, (3.5 if dato_nd["id"] == dato_id_enfocado else 2.0) * dato_z)

            self._dibujar_caja(dato_x, dato_y, dato_caja_w, dato_caja_h, dato_fill_c, dato_outline_c, dato_grosor)
            self.canvas.create_text(
                dato_x,
                dato_y - 9 * dato_z,
                text=f"S({dato_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", dato_f_titulo, "bold"),
            )
            dato_estado_txt = f"= {dato_nd['resultado']}" if dato_nd["estado"] != "pendiente" else f"paso {dato_nd['paso_aparicion']}"
            self.canvas.create_text(
                dato_x,
                dato_y + 10 * dato_z,
                text=dato_estado_txt,
                fill=self.accent_dark if dato_nd["estado"] != "pendiente" else self.text_muted,
                font=("Segoe UI", dato_f_sub, "bold"),
            )

        dato_bbox = self.canvas.bbox("all")
        if dato_bbox:
            dato_x0, dato_y0, dato_x1, dato_y1 = dato_bbox
            dato_pad_x = max(80.0, dato_cw * 0.5)
            dato_pad_y = max(80.0, dato_ch * 0.5)
            self.canvas.configure(
                scrollregion=(
                    min(dato_x0 - dato_pad_x, 0.0),
                    min(dato_y0 - dato_pad_y, 0.0),
                    max(dato_x1 + dato_pad_x, dato_cw),
                    max(dato_y1 + dato_pad_y, dato_ch),
                )
            )

    def _drag_start(self, dato_event):
        self._drag_last = (dato_event.x, dato_event.y)
        self.canvas.configure(cursor="hand2")

    def _drag_move(self, dato_event):
        if self._drag_last is None:
            return
        self.pan_x += dato_event.x - self._drag_last[0]
        self.pan_y += dato_event.y - self._drag_last[1]
        self._drag_last = (dato_event.x, dato_event.y)
        self._dibujar_diagrama()

    def _drag_end(self, _event):
        self._drag_last = None
        self.canvas.configure(cursor="fleur")

    def _scroll_x(self, *dato_args):
        if dato_args[0] == "moveto":
            dato_frac = float(dato_args[1])
            dato_cw = max(1.0, float(self.canvas.winfo_width()))
            dato_total_w = max(dato_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -dato_frac * max(0.0, dato_total_w - dato_cw)
            self._dibujar_diagrama()
        elif dato_args[0] == "scroll":
            self.pan_x -= float(dato_args[1]) * (90.0 if dato_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _scroll_y(self, *dato_args):
        if dato_args[0] == "moveto":
            dato_frac = float(dato_args[1])
            dato_ch = max(1.0, float(self.canvas.winfo_height()))
            dato_total_h = max(dato_ch, self.alto_arbol * self.zoom)
            self.pan_y = -dato_frac * max(0.0, dato_total_h - dato_ch)
            self._dibujar_diagrama()
        elif dato_args[0] == "scroll":
            self.pan_y -= float(dato_args[1]) * (90.0 if dato_args[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _on_mousewheel(self, dato_event):
        if dato_event.delta > 0:
            self._aplicar_zoom(1.12, dato_event.x, dato_event.y)
        elif dato_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, dato_event.x, dato_event.y)

    def _aplicar_zoom(self, dato_factor, dato_cx, dato_cy):
        dato_nuevo = max(self.zoom_min, min(self.zoom_max, self.zoom * dato_factor))
        if abs(dato_nuevo - self.zoom) < 1e-4:
            return
        dato_ratio = dato_nuevo / self.zoom
        self.pan_x = dato_cx - (dato_cx - self.pan_x) * dato_ratio
        self.pan_y = dato_cy - (dato_cy - self.pan_y) * dato_ratio
        self.zoom = dato_nuevo
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_diagrama()

    def resetear_vista(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_diagrama()

    def paso_siguiente(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.indice_paso += 1
            self._actualizar_vista()
        else:
            self._detener_auto()

    def paso_anterior(self):
        self._detener_auto()
        if self.indice_paso >= 0:
            self.indice_paso -= 1
            self._actualizar_vista()

    def reiniciar_pasos(self):
        self._detener_auto()
        self.indice_paso = -1
        self._actualizar_vista()

    def toggle_auto(self):
        if self.auto_job is not None:
            self._detener_auto()
        else:
            if self.indice_paso >= len(self.pasos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(700, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = AppRecursionAnidadaS(dato_root)
    dato_root.mainloop()
