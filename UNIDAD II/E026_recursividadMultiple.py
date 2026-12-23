import tkinter as tk
from tkinter import messagebox, ttk


CONST_PALETA_PASTEL_N = {
    1: ("#FFE4EC", "#D97B9B"),   # Rosa chicle pastel
    2: ("#E8F6FF", "#6BA5CC"),   # Celeste pastel
    3: ("#F3E8FF", "#9E78C9"),   # Lavanda pastel
    4: ("#FFF3D6", "#D4A34A"),   # Durazno / mantequilla pastel
    5: ("#E6F9F0", "#4FA882"),   # Menta pastel
    6: ("#FFEAD9", "#D98A54"),   # Coral suave pastel
    7: ("#ECEEFF", "#7782D1"),   # Lila azulado pastel
    8: ("#F9E6F7", "#C46EC0"),   # Orquídea pastel
    9: ("#E6FAF8", "#4AA89F"),   # Turquesa pastel
    10: ("#FFF0F6", "#D66898"),  # Fresa pastel
}


def construir_arbol_traza(dato_n, dato_nivel=0, dato_padre_id=None, dato_paso_ref=None, eventos=None, nodos=None):
    if dato_paso_ref is None:
        dato_paso_ref = [0]
    if eventos is None:
        eventos = []
    if nodos is None:
        nodos = []

    dato_nodo_id = len(nodos)
    dato_nodo = {
        "id": dato_nodo_id,
        "n": dato_n,
        "nivel": dato_nivel,
        "padre": dato_padre_id,
        "izq": None,
        "der": None,
        "valor": None,
        "estado": "pendiente",  # pendiente | activo | resuelto
        "x": 0.0,
        "y": 0.0,
    }
    nodos.append(dato_nodo)

    dato_paso_ref[0] += 1
    dato_sangria = "  " * dato_nivel
    eventos.append({
        "paso": dato_paso_ref[0],
        "nodo_id": dato_nodo_id,
        "llamada": f"esc({dato_n})",
        "detalle": f"{dato_sangria}Llamada a esc({dato_n})",
        "explicacion": f"Se llama a esc({dato_n}) en el nivel {dato_nivel}.",
        "retorno": "Esperando...",
        "tipo": "call",
    })

    if dato_n == 1:
        dato_nodo["valor"] = 1
        dato_paso_ref[0] += 1
        eventos.append({
            "paso": dato_paso_ref[0],
            "nodo_id": dato_nodo_id,
            "llamada": f"esc({dato_n})",
            "detalle": f"{dato_sangria}Caso base n = 1 -> 1",
            "explicacion": "Caso base: esc(1) devuelve 1.",
            "retorno": "1",
            "tipo": "base",
        })
        return 1, dato_nodo_id

    if dato_n == 2:
        dato_nodo["valor"] = 2
        dato_paso_ref[0] += 1
        eventos.append({
            "paso": dato_paso_ref[0],
            "nodo_id": dato_nodo_id,
            "llamada": f"esc({dato_n})",
            "detalle": f"{dato_sangria}Caso base n = 2 -> 2",
            "explicacion": "Caso base: esc(2) devuelve 2.",
            "retorno": "2",
            "tipo": "base",
        })
        return 2, dato_nodo_id

    dato_val_izq, dato_id_izq = construir_arbol_traza(dato_n - 1, dato_nivel + 1, dato_nodo_id, dato_paso_ref, eventos, nodos)
    dato_val_der, dato_id_der = construir_arbol_traza(dato_n - 2, dato_nivel + 1, dato_nodo_id, dato_paso_ref, eventos, nodos)

    dato_nodo["izq"] = dato_id_izq
    dato_nodo["der"] = dato_id_der

    dato_total = dato_val_izq + dato_val_der
    dato_nodo["valor"] = dato_total

    dato_paso_ref[0] += 1
    eventos.append({
        "paso": dato_paso_ref[0],
        "nodo_id": dato_nodo_id,
        "llamada": f"esc({dato_n})",
        "detalle": f"{dato_sangria}esc({dato_n - 1}) + esc({dato_n - 2}) = {dato_val_izq} + {dato_val_der}",
        "explicacion": f"esc({dato_n}) suma esc({dato_n - 1}) [{dato_val_izq}] + esc({dato_n - 2}) [{dato_val_der}] = {dato_total}.",
        "retorno": str(dato_total),
        "tipo": "return",
    })
    return dato_total, dato_nodo_id


def calcular_posiciones_separadas(nodos, dato_sep_h=126, dato_alto_nivel=122, dato_margen_x=80, dato_margen_top=64):
    """
    Asigna coordenadas x e y garantizando al menos `sep_h` píxeles entre nodos
    adyacentes en cada nivel y centrando cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 860, 480

    dato_contador_hoja = [0]

    def asignar_x_inorder(dato_idx):
        dato_nd = nodos[dato_idx]
        dato_izq = dato_nd["izq"]
        dato_der = dato_nd["der"]

        if dato_izq is not None:
            asignar_x_inorder(dato_izq)

        if dato_izq is None and dato_der is None:
            dato_nd["x"] = dato_contador_hoja[0] * dato_sep_h
            dato_contador_hoja[0] += 1
        elif dato_izq is not None and dato_der is not None:
            dato_nd["x"] = (nodos[dato_izq]["x"] + nodos[dato_der]["x"]) / 2.0
        elif dato_izq is not None:
            dato_nd["x"] = nodos[dato_izq]["x"]
        else:
            dato_nd["x"] = nodos[dato_der]["x"]

        if dato_der is not None:
            asignar_x_inorder(dato_der)

    asignar_x_inorder(0)

    dato_niveles = sorted(set(dato_nd["nivel"] for dato_nd in nodos))
    for dato_niv in dato_niveles:
        dato_en_nivel = sorted([dato_nd for dato_nd in nodos if dato_nd["nivel"] == dato_niv], key=lambda dato_d: dato_d["x"])
        for dato_i in range(1, len(dato_en_nivel)):
            dato_min_x = dato_en_nivel[dato_i - 1]["x"] + dato_sep_h
            if dato_en_nivel[dato_i]["x"] < dato_min_x:
                dato_en_nivel[dato_i]["x"] = dato_min_x

    for dato_niv in reversed(dato_niveles):
        for dato_nd in nodos:
            if dato_nd["nivel"] == dato_niv:
                dato_izq, dato_der = dato_nd["izq"], dato_nd["der"]
                if dato_izq is not None and dato_der is not None:
                    dato_nd["x"] = (nodos[dato_izq]["x"] + nodos[dato_der]["x"]) / 2.0
                elif dato_izq is not None:
                    dato_nd["x"] = nodos[dato_izq]["x"]
                elif dato_der is not None:
                    dato_nd["x"] = nodos[dato_der]["x"]

    for dato_niv in dato_niveles:
        dato_en_nivel = sorted([dato_nd for dato_nd in nodos if dato_nd["nivel"] == dato_niv], key=lambda dato_d: dato_d["x"])
        for dato_i in range(1, len(dato_en_nivel)):
            if dato_en_nivel[dato_i]["x"] - dato_en_nivel[dato_i - 1]["x"] < dato_sep_h:
                dato_en_nivel[dato_i]["x"] = dato_en_nivel[dato_i - 1]["x"] + dato_sep_h

    dato_min_x = min(dato_nd["x"] for dato_nd in nodos)
    for dato_nd in nodos:
        dato_nd["x"] = dato_nd["x"] - dato_min_x + dato_margen_x
        dato_nd["y"] = dato_margen_top + dato_nd["nivel"] * dato_alto_nivel

    dato_max_x = max(dato_nd["x"] for dato_nd in nodos)
    dato_max_y = max(dato_nd["y"] for dato_nd in nodos)

    dato_ancho_total = int(dato_max_x + dato_margen_x + 40)
    dato_alto_total = int(dato_max_y + 92)
    return dato_ancho_total, dato_alto_total


class AppEscaleraFemenina:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("Escalera Recursiva esc(n) — Arrastrar, Zoom y Colores Pastel")
        self.root.geometry("1260x780")
        self.root.minsize(1000, 650)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#D94E86"
        self.accent_dark = "#8E2452"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.eventos = []
        self.nodos = []
        self.ancho_arbol = 860
        self.alto_arbol = 480
        self.indice_paso = -1
        self.auto_job = None
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4

        # Desplazamiento libre con el mouse (pan)
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None
        self._arrastrando = False

        self._configurar_estilos()
        self._construir_ui()
        self.generar_traza(n_inicial=6)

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
            rowheight=27,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        dato_header = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        dato_header.pack(fill="x")

        tk.Label(
            dato_header,
            text="✨ Función Recursiva esc(n) — Mover, Zoom y Colores Pastel",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            dato_header,
            text="Resultado: —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        dato_controls = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        dato_controls.pack(fill="x")

        tk.Label(
            dato_controls,
            text="Valor de n (1–10):",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="6")
        dato_spin = tk.Spinbox(
            dato_controls,
            from_=1,
            to=10,
            width=5,
            textvariable=self.var_n,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
        )
        dato_spin.pack(side="left", padx=(8, 12))

        ttk.Button(dato_controls, text="Generar", style="Rosa.TButton", command=self.on_generar).pack(side="left", padx=4)
        ttk.Button(dato_controls, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=4)
        ttk.Button(dato_controls, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=4)
        self.btn_auto = ttk.Button(dato_controls, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=4)
        ttk.Button(dato_controls, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=4)

        self.btn_zoom = ttk.Button(dato_controls, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista_canvas)
        self.btn_zoom.pack(side="left", padx=(10, 4))

        self.lbl_paso = tk.Label(
            dato_controls,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        dato_body = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        dato_body.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        dato_left_card = tk.Frame(dato_body, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        dato_body.add(dato_left_card, stretch="always", minsize=560)

        dato_top_left = tk.Frame(dato_left_card, bg=self.bg_card, padx=12, pady=8)
        dato_top_left.pack(fill="x")

        tk.Label(
            dato_top_left,
            text="🌸 Árbol Pastel (Arrastra para mover · Rueda para zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        dato_leyenda = tk.Frame(dato_top_left, bg=self.bg_card)
        dato_leyenda.pack(side="right")
        self._agregar_muestra_pastel(dato_leyenda, 1, "n=1")
        self._agregar_muestra_pastel(dato_leyenda, 2, "n=2")
        self._agregar_muestra_pastel(dato_leyenda, 3, "n=3")
        self._agregar_muestra_pastel(dato_leyenda, 4, "n=4")
        self._agregar_muestra_pastel(dato_leyenda, 5, "n=5")
        self._agregar_muestra_pastel(dato_leyenda, 6, "n≥6")

        dato_canvas_wrap = tk.Frame(dato_left_card, bg=self.bg_card)
        dato_canvas_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(dato_canvas_wrap, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        dato_scroll_x = ttk.Scrollbar(dato_canvas_wrap, orient="horizontal", command=self._on_scroll_x)
        dato_scroll_y = ttk.Scrollbar(dato_canvas_wrap, orient="vertical", command=self._on_scroll_y)
        self.canvas.configure(xscrollcommand=dato_scroll_x.set, yscrollcommand=dato_scroll_y.set)

        dato_scroll_y.pack(side="right", fill="y")
        dato_scroll_x.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_arbol(self._id_nodo_enfocado()))
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda dato_e: self._aplicar_zoom(1.12, dato_e.x, dato_e.y))
        self.canvas.bind("<Button-5>", lambda dato_e: self._aplicar_zoom(1 / 1.12, dato_e.x, dato_e.y))

        # Arrastrar con clic izquierdo o clic central
        for dato_seq_press in ("<ButtonPress-1>", "<ButtonPress-2>"):
            self.canvas.bind(dato_seq_press, self._on_drag_start)
        for dato_seq_motion in ("<B1-Motion>", "<B2-Motion>"):
            self.canvas.bind(dato_seq_motion, self._on_drag_move)
        for dato_seq_release in ("<ButtonRelease-1>", "<ButtonRelease-2>"):
            self.canvas.bind(dato_seq_release, self._on_drag_end)

        self.lbl_explicacion = tk.Label(
            dato_left_card,
            text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        dato_right_panel = tk.Frame(dato_body, bg=self.bg_main)
        dato_body.add(dato_right_panel, stretch="never", minsize=400)

        dato_reglas_card = tk.Frame(
            dato_right_panel,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        dato_reglas_card.pack(fill="x", pady=(0, 10))

        tk.Label(
            dato_reglas_card,
            text="Definición esc(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            dato_reglas_card,
            text="• n == 1 → 1  (caso base)\n• n == 2 → 2  (caso base)\n• n > 2  → esc(n - 1) + esc(n - 2)",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        dato_tabla_card = tk.Frame(dato_right_panel, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        dato_tabla_card.pack(fill="both", expand=True)

        tk.Label(
            dato_tabla_card,
            text="📋 Tabla de Prueba de Escritorio",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        dato_cols = ("paso", "llamada", "detalle", "retorno")
        self.tree = ttk.Treeview(dato_tabla_card, columns=dato_cols, show="headings", style="Traza.Treeview")
        self.tree.heading("paso", text="#")
        self.tree.heading("llamada", text="Llamada")
        self.tree.heading("detalle", text="Operación / Nivel")
        self.tree.heading("retorno", text="Retorno")

        self.tree.column("paso", width=40, anchor="center")
        self.tree.column("llamada", width=74, anchor="center")
        self.tree.column("detalle", width=195, anchor="w")
        self.tree.column("retorno", width=85, anchor="center")

        dato_tree_scroll = ttk.Scrollbar(dato_tabla_card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=dato_tree_scroll.set)
        dato_tree_scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _agregar_muestra_pastel(self, dato_parent, dato_n_clave, dato_texto):
        fill, dato_border = CONST_PALETA_PASTEL_N[dato_n_clave]
        dato_item = tk.Frame(dato_parent, bg=self.bg_card)
        dato_item.pack(side="left", padx=4)
        dato_c = tk.Canvas(dato_item, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        dato_c.pack(side="left", padx=(0, 2))
        dato_c.create_rectangle(1, 1, 11, 11, fill=fill, outline=dato_border, width=1.5)
        tk.Label(dato_item, text=dato_texto, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def _on_drag_start(self, dato_event):
        self._drag_last_x = dato_event.x
        self._drag_last_y = dato_event.y
        self._arrastrando = True
        self.canvas.configure(cursor="hand2")

    def _on_drag_move(self, dato_event):
        if not self._arrastrando or self._drag_last_x is None or self._drag_last_y is None:
            return
        dato_dx = dato_event.x - self._drag_last_x
        dato_dy = dato_event.y - self._drag_last_y
        self._drag_last_x = dato_event.x
        self._drag_last_y = dato_event.y
        self.pan_x += dato_dx
        self.pan_y += dato_dy
        self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_drag_end(self, _event):
        self._arrastrando = False
        self._drag_last_x = None
        self._drag_last_y = None
        self.canvas.configure(cursor="fleur")

    def _on_scroll_x(self, *dato_args):
        if dato_args[0] == "moveto":
            dato_frac = float(dato_args[1])
            dato_cw = max(1.0, float(self.canvas.winfo_width()))
            dato_total_w = max(dato_cw, self.ancho_arbol * self.zoom)
            self.pan_x = -dato_frac * max(0.0, dato_total_w - dato_cw)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif dato_args[0] == "scroll":
            dato_paso = float(dato_args[1]) * (90.0 if dato_args[2] == "units" else 260.0)
            self.pan_x -= dato_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_scroll_y(self, *dato_args):
        if dato_args[0] == "moveto":
            dato_frac = float(dato_args[1])
            dato_ch = max(1.0, float(self.canvas.winfo_height()))
            dato_total_h = max(dato_ch, self.alto_arbol * self.zoom)
            self.pan_y = -dato_frac * max(0.0, dato_total_h - dato_ch)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif dato_args[0] == "scroll":
            dato_paso = float(dato_args[1]) * (90.0 if dato_args[2] == "units" else 260.0)
            self.pan_y -= dato_paso
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_mousewheel(self, dato_event):
        if dato_event.delta > 0:
            self._aplicar_zoom(1.12, dato_event.x, dato_event.y)
        elif dato_event.delta < 0:
            self._aplicar_zoom(1 / 1.12, dato_event.x, dato_event.y)

    def _aplicar_zoom(self, dato_factor, dato_cx_screen=None, dato_cy_screen=None):
        dato_nuevo_zoom = max(self.zoom_min, min(self.zoom_max, self.zoom * dato_factor))
        if abs(dato_nuevo_zoom - self.zoom) < 1e-4:
            return

        if dato_cx_screen is not None and dato_cy_screen is not None:
            dato_ratio = dato_nuevo_zoom / self.zoom
            # Ajustar pan_x / pan_y para que el punto bajo el cursor permanezca fijo
            self.pan_x = dato_cx_screen - (dato_cx_screen - self.pan_x) * dato_ratio
            self.pan_y = dato_cy_screen - (dato_cy_screen - self.pan_y) * dato_ratio

        self.zoom = dato_nuevo_zoom
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def resetear_vista_canvas(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def on_generar(self):
        self._detener_auto()
        try:
            dato_n = int(self.var_n.get())
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número entero entre 1 y 10.")
            return

        if not (1 <= dato_n <= 10):
            messagebox.showwarning("Fuera de rango", "Ingresa un valor de n entre 1 y 10.")
            return

        self.pan_x = 0.0
        self.pan_y = 0.0
        self.generar_traza(dato_n)

    def generar_traza(self, n_inicial):
        self.eventos = []
        self.nodos = []
        dato_resultado_final, _ = construir_arbol_traza(n_inicial, eventos=self.eventos, nodos=self.nodos)
        self.ancho_arbol, self.alto_arbol = calcular_posiciones_separadas(self.nodos)

        self.lbl_resultado.config(text=f"Resultado esc({n_inicial}) = {dato_resultado_final}")

        for dato_item in self.tree.get_children():
            self.tree.delete(dato_item)

        for dato_ev in self.eventos:
            self.tree.insert(
                "",
                "end",
                iid=str(dato_ev["paso"]),
                values=(dato_ev["paso"], dato_ev["llamada"], dato_ev["detalle"], dato_ev["retorno"]),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _reset_estados_nodos(self):
        for dato_nd in self.nodos:
            dato_nd["estado"] = "pendiente"

    def _id_nodo_enfocado(self):
        if 0 <= self.indice_paso < len(self.eventos):
            return self.eventos[self.indice_paso]["nodo_id"]
        return None

    def _actualizar_vista(self):
        self._reset_estados_nodos()

        for dato_i in range(self.indice_paso + 1):
            dato_ev = self.eventos[dato_i]
            dato_nd = self.nodos[dato_ev["nodo_id"]]
            if dato_ev["tipo"] in ("base", "return"):
                dato_nd["estado"] = "resuelto"
            elif dato_nd["estado"] != "resuelto":
                dato_nd["estado"] = "activo"

        dato_total_pasos = len(self.eventos)
        dato_actual_num = self.indice_paso + 1
        self.lbl_paso.config(text=f"Paso {dato_actual_num} / {dato_total_pasos}")

        if 0 <= self.indice_paso < dato_total_pasos:
            dato_ev_actual = self.eventos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {dato_ev_actual['paso']}: {dato_ev_actual['explicacion']}")
            iid = str(dato_ev_actual["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_arbol(self._id_nodo_enfocado())

    def _colores_nodo_pastel(self, dato_nd, dato_es_enfocado):
        dato_fill_pastel, dato_border_pastel = CONST_PALETA_PASTEL_N.get(dato_nd["n"], ("#FDE8EF", "#C96A92"))

        if dato_es_enfocado:
            return dato_fill_pastel, self.accent_dark, max(2.0, 3.5 * self.zoom)
        if dato_nd["estado"] == "pendiente":
            return "#FFFDFE", dato_border_pastel, max(1.0, 1.5 * self.zoom)
        return dato_fill_pastel, dato_border_pastel, max(1.2, 2.2 * self.zoom)

    def _dibujar_caja_nodo(self, dato_x, dato_y, dato_w, dato_h, fill, outline, width):
        dato_r = max(4.0, 10.0 * self.zoom)
        dato_x0, dato_y0, dato_x1, dato_y1 = dato_x - dato_w / 2, dato_y - dato_h / 2, dato_x + dato_w / 2, dato_y + dato_h / 2
        dato_puntos = [
            dato_x0 + dato_r, dato_y0,
            dato_x1 - dato_r, dato_y0,
            dato_x1, dato_y0,
            dato_x1, dato_y0 + dato_r,
            dato_x1, dato_y1 - dato_r,
            dato_x1, dato_y1,
            dato_x1 - dato_r, dato_y1,
            dato_x0 + dato_r, dato_y1,
            dato_x0, dato_y1,
            dato_x0, dato_y1 - dato_r,
            dato_x0, dato_y0 + dato_r,
            dato_x0, dato_y0,
        ]
        self.canvas.create_polygon(dato_puntos, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_arbol(self, dato_id_enfocado):
        self.canvas.delete("all")
        if not self.nodos:
            return

        dato_z = self.zoom
        dato_cw = max(1.0, float(self.canvas.winfo_width()))
        dato_ch = max(1.0, float(self.canvas.winfo_height()))
        dato_ancho_escalado = self.ancho_arbol * dato_z
        dato_alto_escalado = self.alto_arbol * dato_z

        dato_base_center_x = max(0.0, (dato_cw - dato_ancho_escalado) / 2.0)
        dato_ox = dato_base_center_x + self.pan_x
        dato_oy = self.pan_y

        dato_tam_nivel = max(6, int(round(8 * dato_z)))
        dato_niveles = sorted(set(dato_nd["nivel"] for dato_nd in self.nodos))
        for dato_niv in dato_niveles:
            dato_y_niv = next(dato_nd["y"] for dato_nd in self.nodos if dato_nd["nivel"] == dato_niv) * dato_z + dato_oy
            self.canvas.create_line(
                dato_ox + 14 * dato_z,
                dato_y_niv,
                dato_ox + dato_ancho_escalado - 14 * dato_z,
                dato_y_niv,
                fill="#FCEEF3",
                dash=(4, 4),
            )
            self.canvas.create_text(
                dato_ox + 18 * dato_z,
                dato_y_niv - 18 * dato_z,
                text=f"Nivel {dato_niv}",
                anchor="w",
                fill="#C288A3",
                font=("Segoe UI", dato_tam_nivel, "bold"),
            )

        dato_caja_w, dato_caja_h = 72 * dato_z, 46 * dato_z
        dato_tam_titulo = max(7, int(round(9 * dato_z)))
        dato_tam_sub = max(6, int(round(8 * dato_z)))
        dato_tam_rama = max(6, int(round(8 * dato_z)))

        for dato_nd in self.nodos:
            dato_px, dato_py = dato_nd["x"] * dato_z + dato_ox, dato_nd["y"] * dato_z + dato_oy
            _, dato_border_padre = CONST_PALETA_PASTEL_N.get(dato_nd["n"], ("#FDE8EF", "#C96A92"))
            for dato_etiqueta_rama, dato_h_idx in (("n-1", dato_nd["izq"]), ("n-2", dato_nd["der"])):
                if dato_h_idx is not None:
                    dato_hijo = self.nodos[dato_h_idx]
                    dato_hx, dato_hy = dato_hijo["x"] * dato_z + dato_ox, dato_hijo["y"] * dato_z + dato_oy
                    dato_activa = dato_hijo["estado"] != "pendiente"
                    _, dato_border_hijo = CONST_PALETA_PASTEL_N.get(dato_hijo["n"], ("#FDE8EF", "#C96A92"))
                    dato_color_linea = dato_border_hijo if dato_activa else "#E8C8D5"
                    dato_grosor = max(1.0, (2.4 if dato_activa else 1.4) * dato_z)

                    dato_y_inicio = dato_py + dato_caja_h / 2
                    dato_y_fin = dato_hy - dato_caja_h / 2
                    self.canvas.create_line(dato_px, dato_y_inicio, dato_hx, dato_y_fin, fill=dato_color_linea, width=dato_grosor)

                    dato_mx = dato_px + (dato_hx - dato_px) * 0.42 + (-18 if dato_etiqueta_rama == "n-1" else 18) * dato_z
                    dato_my = dato_y_inicio + (dato_y_fin - dato_y_inicio) * 0.42
                    self.canvas.create_text(
                        dato_mx,
                        dato_my,
                        text=dato_etiqueta_rama,
                        fill=dato_border_padre if dato_activa else "#B68DA1",
                        font=("Segoe UI", dato_tam_rama, "bold"),
                    )

        for dato_nd in self.nodos:
            dato_x, dato_y = dato_nd["x"] * dato_z + dato_ox, dato_nd["y"] * dato_z + dato_oy
            dato_fill_c, dato_outline_c, dato_grosor = self._colores_nodo_pastel(dato_nd, dato_nd["id"] == dato_id_enfocado)
            self._dibujar_caja_nodo(dato_x, dato_y, dato_caja_w, dato_caja_h, dato_fill_c, dato_outline_c, dato_grosor)

            self.canvas.create_text(
                dato_x,
                dato_y - 9 * dato_z,
                text=f"esc({dato_nd['n']})",
                fill=self.text_main,
                font=("Segoe UI", dato_tam_titulo, "bold"),
            )

            dato_subtexto = f"= {dato_nd['valor']}" if dato_nd["estado"] == "resuelto" else ("base" if dato_nd["n"] in (1, 2) else "?")
            dato_color_sub = self.accent_dark if dato_nd["estado"] == "resuelto" else self.text_muted
            self.canvas.create_text(
                dato_x,
                dato_y + 10 * dato_z,
                text=dato_subtexto,
                fill=dato_color_sub,
                font=("Segoe UI", dato_tam_sub, "bold"),
            )

        # Sincronizar barras de desplazamiento con el desplazamiento actual
        dato_bbox = self.canvas.bbox("all")
        if dato_bbox:
            dato_x0, dato_y0, dato_x1, dato_y1 = dato_bbox
            dato_pad_x = max(80.0, dato_cw * 0.5)
            dato_pad_y = max(80.0, dato_ch * 0.5)
            dato_rx0 = min(dato_x0 - dato_pad_x, 0.0)
            dato_ry0 = min(dato_y0 - dato_pad_y, 0.0)
            dato_rx1 = max(dato_x1 + dato_pad_x, dato_cw)
            dato_ry1 = max(dato_y1 + dato_pad_y, dato_ch)
            self.canvas.configure(scrollregion=(dato_rx0, dato_ry0, dato_rx1, dato_ry1))

    def paso_siguiente(self):
        if self.indice_paso < len(self.eventos) - 1:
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
            if self.indice_paso >= len(self.eventos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(650, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = AppEscaleraFemenina(dato_root)
    dato_root.mainloop()
