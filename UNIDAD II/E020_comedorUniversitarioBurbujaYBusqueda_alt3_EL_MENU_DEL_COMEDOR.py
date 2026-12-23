import tkinter as tk
from tkinter import ttk


def obtener_platos():
    dato_raw = [
        (1, "Aji de gallina", 8, 45),
        (2, "Chairo", 5, 60),
        (3, "Trucha frita", 12, 25),
        (4, "Lomo saltado", 10, 50),
        (5, "Sopa de quinua", 4, 70),
        (6, "Pollo broaster", 9, 40),
        (7, "Cuy chactado", 25, 8),
        (8, "Tallarin saltado", 7, 30),
    ]
    return [
        {
            "orden": dato_o,
            "nombre": dato_n,
            "precio": dato_p,
            "unidades": dato_u,
            "ingreso": dato_p * dato_u,
        }
        for dato_o, dato_n, dato_p, dato_u in dato_raw
    ]


def antes_en_ranking(dato_a, dato_b):
    if dato_a["ingreso"] != dato_b["ingreso"]:
        return dato_a["ingreso"] > dato_b["ingreso"]
    return dato_a["unidades"] > dato_b["unidades"]


def burbuja_bandera(dato_lista_original):
    dato_arr = [dict(dato_x) for dato_x in dato_lista_original]
    dato_n = len(dato_arr)
    dato_comps = 0
    dato_inters = 0
    dato_pasadas = 0

    for dato_i in range(dato_n - 1):
        dato_pasadas += 1
        dato_cambio = False
        for dato_j in range(dato_n - 1 - dato_i):
            dato_comps += 1
            if not antes_en_ranking(dato_arr[dato_j], dato_arr[dato_j + 1]):
                dato_arr[dato_j], dato_arr[dato_j + 1] = dato_arr[dato_j + 1], dato_arr[dato_j]
                dato_inters += 1
                dato_cambio = True
        if not dato_cambio:
            break

    return {
        "ordenado": dato_arr,
        "comparaciones": dato_comps,
        "intercambios": dato_inters,
        "pasadas": dato_pasadas,
    }


def buscar_nombre_secuencial(dato_ranking, dato_nombre):
    dato_objetivo = dato_nombre.strip().lower()
    for dato_idx, dato_plato in enumerate(dato_ranking):
        if dato_plato["nombre"].lower() == dato_objetivo:
            return dato_idx + 1, dato_plato
    return -1, None


def buscar_primer_menor_250(dato_ranking):
    for dato_idx, dato_plato in enumerate(dato_ranking):
        if dato_plato["ingreso"] < 250:
            return dato_idx + 1, dato_plato
    return -1, None


def resumen_general(dato_platos):
    dato_total_ing = sum(dato_p["ingreso"] for dato_p in dato_platos)
    dato_prom_ing = dato_total_ing / len(dato_platos)
    dato_sobre_prom = sum(1 for dato_p in dato_platos if dato_p["ingreso"] > dato_prom_ing)
    dato_total_uni = sum(dato_p["unidades"] for dato_p in dato_platos)
    dato_mas_vendido = max(dato_platos, key=lambda dato_p: dato_p["unidades"])
    return {
        "total_ingreso": dato_total_ing,
        "promedio": dato_prom_ing,
        "sobre_promedio": dato_sobre_prom,
        "total_unidades": dato_total_uni,
        "mas_vendido": dato_mas_vendido,
    }


class VentanaComedorFemenina:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("El Menu del Comedor Universitario")
        self.root.geometry("1120x740")
        self.root.minsize(960, 650)

        self.bg_main = "#FFF8FA"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDECEF"
        self.border_col = "#F7CFD8"
        self.text_dark = "#4A2C3A"
        self.text_muted = "#8D6A79"
        self.accent_rose = "#E76F9A"
        self.accent_rose_hover = "#D45684"
        self.accent_plum = "#9D6B9F"
        self.accent_peach = "#F4978E"

        self.root.configure(bg=self.bg_main)

        self.platos = obtener_platos()
        self.res_orig = burbuja_bandera(self.platos)
        self.ranking = self.res_orig["ordenado"]
        self.stats = resumen_general(self.platos)

        self.escenarios = {
            "Original": self.res_orig,
            "Ya ordenado": burbuja_bandera(self.ranking),
            "Invertido": burbuja_bandera(list(reversed(self.ranking))),
        }

        self.secciones = {}
        self.botones_nav = {}

        self._configurar_estilos()
        self._construir_interfaz()
        self._mostrar_seccion("ranking")

    def _configurar_estilos(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Rosa.Treeview",
            background=self.bg_card,
            foreground=self.text_dark,
            fieldbackground=self.bg_card,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Rosa.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.text_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Rosa.Treeview",
            background=[("selected", "#FAD2DC")],
            foreground=[("selected", self.text_dark)],
        )

    def _crear_boton_estilizado(self, dato_parent, dato_texto, dato_comando, bg=None, fg="#FFFFFF", padx=14, pady=7, font_size=9):
        dato_color_base = bg if bg else self.accent_rose
        return tk.Button(
            dato_parent,
            text=dato_texto,
            command=dato_comando,
            bg=dato_color_base,
            fg=fg,
            activebackground=self.accent_rose_hover,
            activeforeground="#FFFFFF",
            font=("Segoe UI", font_size, "bold"),
            relief="flat",
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def _construir_interfaz(self):
        dato_header = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=14)
        dato_header.pack(fill="x")

        tk.Label(
            dato_header,
            text="El Menu del Comedor Universitario",
            font=("Segoe UI", 18, "bold"),
            fg=self.text_dark,
            bg=self.bg_main,
        ).pack(anchor="w")

        tk.Label(
            dato_header,
            text="Ranking con burbuja y bandera (ingreso descendente y desempate por unidades) - Busqueda secuencial",
            font=("Segoe UI", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(anchor="w", pady=(2, 0))

        self._construir_kpis()
        self._construir_barra_botones_nav()

        self.area_contenido = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=8)
        self.area_contenido.pack(fill="both", expand=True)

        self.secciones["ranking"] = self._crear_seccion_ranking(self.area_contenido)
        self.secciones["busqueda"] = self._crear_seccion_busqueda(self.area_contenido)
        self.secciones["escenarios"] = self._crear_seccion_escenarios(self.area_contenido)
        self.secciones["interpretacion"] = self._crear_seccion_interpretacion(self.area_contenido)

    def _construir_kpis(self):
        dato_kpis = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=4)
        dato_kpis.pack(fill="x")

        dato_items = [
            ("INGRESO TOTAL", f"S/ {self.stats['total_ingreso']}", "#D84A7E"),
            ("PROMEDIO", f"S/ {self.stats['promedio']:.2f}", "#8E5B94"),
            ("SOBRE PROMEDIO", f"{self.stats['sobre_promedio']} platos", "#C8647B"),
            ("UNIDADES TOTALES", f"{self.stats['total_unidades']} u.", "#D97757"),
            ("MAS VENDIDO", f"{self.stats['mas_vendido']['nombre']} ({self.stats['mas_vendido']['unidades']})", "#B5527C"),
        ]

        for dato_idx, (dato_titulo, dato_valor, dato_col) in enumerate(dato_items):
            dato_card = tk.Frame(
                dato_kpis,
                bg=self.bg_card,
                padx=14,
                pady=10,
                highlightbackground=self.border_col,
                highlightthickness=1,
            )
            dato_card.grid(row=0, column=dato_idx, padx=(0, 10 if dato_idx < len(dato_items) - 1 else 0), sticky="nsew")
            dato_kpis.columnconfigure(dato_idx, weight=1)

            tk.Label(dato_card, text=dato_titulo, font=("Segoe UI", 8, "bold"), fg=self.text_muted, bg=self.bg_card).pack(anchor="w")
            tk.Label(dato_card, text=dato_valor, font=("Segoe UI", 11, "bold"), fg=dato_col, bg=self.bg_card).pack(anchor="w", pady=(3, 0))

    def _construir_barra_botones_nav(self):
        dato_barra = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=6)
        dato_barra.pack(fill="x", pady=(6, 2))

        dato_menu_items = [
            ("ranking", "1-3. Ranking y Barras"),
            ("busqueda", "4. Busqueda Secuencial"),
            ("escenarios", "5. Escenarios y Metricas"),
            ("interpretacion", "6. Interpretacion"),
        ]

        for dato_clave, dato_etiqueta in dato_menu_items:
            dato_btn = self._crear_boton_estilizado(
                dato_barra,
                dato_etiqueta,
                lambda dato_k=dato_clave: self._mostrar_seccion(dato_k),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=16,
                pady=8,
                font_size=10,
            )
            dato_btn.pack(side="left", padx=(0, 8))
            self.botones_nav[dato_clave] = dato_btn

    def _mostrar_seccion(self, dato_clave_activa):
        for dato_clave, dato_frame in self.secciones.items():
            dato_frame.pack_forget()
            dato_btn = self.botones_nav[dato_clave]
            if dato_clave == dato_clave_activa:
                dato_btn.config(bg=self.accent_rose, fg="#FFFFFF")
            else:
                dato_btn.config(bg=self.bg_soft, fg=self.text_dark)
        self.secciones[dato_clave_activa].pack(fill="both", expand=True)

    def _crear_seccion_ranking(self, dato_parent):
        dato_frame = tk.Frame(dato_parent, bg=self.bg_main)

        dato_izq = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        dato_der = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_der.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            dato_izq,
            text="Ranking Ordenado de Platos",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        dato_cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        dato_tree = ttk.Treeview(dato_izq, columns=dato_cols, show="headings", height=9, style="Rosa.Treeview")
        for dato_c, dato_txt, dato_w in [
            ("puesto", "#", 45),
            ("plato", "Plato", 155),
            ("precio", "Precio", 65),
            ("unidades", "Unid.", 65),
            ("ingreso", "Ingreso", 80),
        ]:
            dato_tree.heading(dato_c, text=dato_txt)
            dato_tree.column(dato_c, width=dato_w, anchor="center" if dato_c != "plato" else "w")

        for dato_idx, dato_p in enumerate(self.ranking):
            dato_tree.insert(
                "",
                "end",
                values=(dato_idx + 1, dato_p["nombre"], f"S/ {dato_p['precio']}", dato_p["unidades"], f"S/ {dato_p['ingreso']}"),
            )
        dato_tree.pack(fill="both", expand=True)

        tk.Label(
            dato_der,
            text="Barras de Ingreso por Plato (S/)",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        tk.Label(
            dato_der,
            text=f"Linea punteada: Promedio semanal (S/ {self.stats['promedio']:.2f})",
            font=("Segoe UI", 9),
            fg=self.text_muted,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        dato_canvas = tk.Canvas(dato_der, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        dato_canvas.pack(fill="both", expand=True)

        dato_paleta = ["#F48FB1", "#CE93D8", "#F48FB1", "#FFAB91", "#F48FB1", "#CE93D8", "#FFAB91", "#F48FB1"]
        dato_max_ing = max(dato_p["ingreso"] for dato_p in self.ranking)
        dato_prom = self.stats["promedio"]

        def dibujar_barras(dato_event=None):
            dato_canvas.delete("all")
            dato_w = dato_canvas.winfo_width()
            dato_h = dato_canvas.winfo_height()
            if dato_w < 120 or dato_h < 120:
                return

            dato_izq_m = 130
            dato_der_m = 62
            dato_sup_m = 14
            dato_inf_m = 26
            dato_area_w = max(40, dato_w - dato_izq_m - dato_der_m)
            dato_area_h = max(40, dato_h - dato_sup_m - dato_inf_m)
            dato_paso = dato_area_h / len(self.ranking)
            dato_alto_b = max(12, dato_paso * 0.62)

            for dato_i, dato_p in enumerate(self.ranking):
                dato_yc = dato_sup_m + dato_paso * dato_i + dato_paso / 2
                dato_largo = (dato_p["ingreso"] / dato_max_ing) * dato_area_w
                dato_canvas.create_text(
                    dato_izq_m - 8,
                    dato_yc,
                    text=f"{dato_i + 1}. {dato_p['nombre']}",
                    anchor="e",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold" if dato_p["ingreso"] > dato_prom else "normal"),
                )
                dato_canvas.create_rectangle(dato_izq_m, dato_yc - dato_alto_b / 2, dato_izq_m + dato_area_w, dato_yc + dato_alto_b / 2, fill="#FCE4EC", outline="")
                dato_canvas.create_rectangle(dato_izq_m, dato_yc - dato_alto_b / 2, dato_izq_m + dato_largo, dato_yc + dato_alto_b / 2, fill=dato_paleta[dato_i % len(dato_paleta)], outline="")
                dato_canvas.create_text(
                    dato_izq_m + dato_largo + 7,
                    dato_yc,
                    text=f"S/ {dato_p['ingreso']}",
                    anchor="w",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold"),
                )

            dato_x_prom = dato_izq_m + (dato_prom / dato_max_ing) * dato_area_w
            dato_canvas.create_line(dato_x_prom, dato_sup_m - 4, dato_x_prom, dato_h - dato_inf_m + 4, fill=self.accent_plum, dash=(5, 3), width=2)
            dato_canvas.create_text(
                dato_x_prom,
                dato_h - dato_inf_m + 14,
                text=f"Prom S/ {dato_prom:.1f}",
                fill=self.accent_plum,
                font=("Segoe UI", 8, "bold"),
            )

        dato_canvas.bind("<Configure>", dibujar_barras)
        return dato_frame

    def _crear_seccion_busqueda(self, dato_parent):
        dato_frame = tk.Frame(dato_parent, bg=self.bg_main)

        dato_card1 = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_card1.pack(fill="x", pady=(0, 12))

        tk.Label(
            dato_card1,
            text="4(a). Busqueda secuencial por nombre en el ranking",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        dato_fila = tk.Frame(dato_card1, bg=self.bg_card)
        dato_fila.pack(fill="x", pady=10)

        dato_entrada = tk.Entry(
            dato_fila,
            font=("Segoe UI", 10),
            bg="#FFFBFD",
            fg=self.text_dark,
            insertbackground=self.accent_rose,
            highlightbackground=self.border_col,
            highlightthickness=1,
            relief="flat",
            width=28,
        )
        dato_entrada.insert(0, "Trucha frita")
        dato_entrada.pack(side="left", padx=(0, 10), ipady=5)

        dato_res_lbl = tk.Label(dato_card1, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        dato_res_lbl.pack(anchor="w")

        def ejecutar_busqueda(dato_texto=None):
            dato_nombre = dato_texto if dato_texto is not None else dato_entrada.get()
            dato_entrada.delete(0, "end")
            dato_entrada.insert(0, dato_nombre)
            dato_puesto, dato_plato = buscar_nombre_secuencial(self.ranking, dato_nombre)
            if dato_plato:
                dato_res_lbl.config(
                    text=f"Encontrado: '{dato_plato['nombre']}' esta en el puesto #{dato_puesto} (Ingreso: S/ {dato_plato['ingreso']}, {dato_plato['unidades']} u.)",
                    fg="#B83B6F",
                )
            else:
                dato_res_lbl.config(
                    text=f"'{dato_nombre.strip()}' no figura en el ranking (resultado: -1).",
                    fg=self.accent_plum,
                )

        self._crear_boton_estilizado(dato_fila, "Buscar", lambda: ejecutar_busqueda(), bg=self.accent_rose).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(dato_fila, "Existe: Trucha frita", lambda: ejecutar_busqueda("Trucha frita"), bg=self.accent_plum).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(dato_fila, "No existe: Arroz con pollo", lambda: ejecutar_busqueda("Arroz con pollo"), bg=self.accent_peach).pack(side="left")

        ejecutar_busqueda("Trucha frita")

        dato_card2 = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_card2.pack(fill="x")

        tk.Label(
            dato_card2,
            text="4(b). Primer plato del ranking con ingreso menor a S/ 250",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        dato_p_250, dato_pl_250 = buscar_primer_menor_250(self.ranking)
        if dato_pl_250:
            dato_txt_250 = f"Puesto #{dato_p_250}: {dato_pl_250['nombre']} con ingreso S/ {dato_pl_250['ingreso']} ({dato_pl_250['unidades']} unidades)"
        else:
            dato_txt_250 = "Ningun plato tiene ingreso menor a S/ 250."

        tk.Label(dato_card2, text=dato_txt_250, font=("Segoe UI", 10, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(8, 0))

        return dato_frame

    def _crear_seccion_escenarios(self, dato_parent):
        dato_frame = tk.Frame(dato_parent, bg=self.bg_main)

        dato_panel_btns = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=18,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_panel_btns.pack(fill="x", pady=(0, 10))

        tk.Label(
            dato_panel_btns,
            text="5. Elige un escenario para ver el trabajo de Burbuja con Bandera",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        dato_fila_btns = tk.Frame(dato_panel_btns, bg=self.bg_card)
        dato_fila_btns.pack(anchor="w")

        dato_lbl_metricas = tk.Label(dato_panel_btns, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        dato_lbl_metricas.pack(anchor="w", pady=(10, 0))

        dato_cuerpo = tk.Frame(dato_frame, bg=self.bg_main)
        dato_cuerpo.pack(fill="both", expand=True)

        dato_caja_barras = tk.Frame(
            dato_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_caja_barras.pack(side="left", fill="both", expand=True, padx=(0, 8))

        dato_caja_lista = tk.Frame(
            dato_cuerpo,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_caja_lista.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(dato_caja_barras, text="Barras de Pasadas, Comparaciones e Intercambios", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        dato_canvas_m = tk.Canvas(dato_caja_barras, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        dato_canvas_m.pack(fill="both", expand=True)

        tk.Label(dato_caja_lista, text="Orden Resultante del Escenario", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        dato_listbox = tk.Listbox(
            dato_caja_lista,
            bg="#FFFBFD",
            fg=self.text_dark,
            selectbackground="#FAD2DC",
            selectforeground=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        dato_listbox.pack(fill="both", expand=True)

        dato_botones_esc = {}

        def dibujar_metricas(dato_event=None):
            dato_canvas_m.delete("all")
            dato_w = dato_canvas_m.winfo_width()
            dato_h = dato_canvas_m.winfo_height()
            if dato_w < 120 or dato_h < 120:
                return

            dato_m_izq, dato_m_der, dato_m_sup, dato_m_inf = 135, 50, 14, 18
            dato_aw = max(40, dato_w - dato_m_izq - dato_m_der)
            dato_ah = max(40, dato_h - dato_m_sup - dato_m_inf)

            dato_filas = []
            for dato_nom, dato_d in self.escenarios.items():
                dato_filas.append((f"{dato_nom} - Pasadas", dato_d["pasadas"], "#F48FB1"))
                dato_filas.append((f"{dato_nom} - Comps", dato_d["comparaciones"], "#CE93D8"))
                dato_filas.append((f"{dato_nom} - Interc", dato_d["intercambios"], "#FFAB91"))

            dato_max_v = max(dato_v for _, dato_v, _ in dato_filas) or 1
            dato_paso = dato_ah / len(dato_filas)
            dato_alto = max(10, dato_paso * 0.62)

            for dato_i, (dato_etq, dato_val, dato_col) in enumerate(dato_filas):
                dato_yc = dato_m_sup + dato_paso * dato_i + dato_paso / 2
                dato_largo = (dato_val / dato_max_v) * dato_aw
                dato_canvas_m.create_text(dato_m_izq - 8, dato_yc, text=dato_etq, anchor="e", fill=self.text_dark, font=("Segoe UI", 8, "bold"))
                dato_canvas_m.create_rectangle(dato_m_izq, dato_yc - dato_alto / 2, dato_m_izq + dato_aw, dato_yc + dato_alto / 2, fill="#FCE4EC", outline="")
                dato_canvas_m.create_rectangle(dato_m_izq, dato_yc - dato_alto / 2, dato_m_izq + dato_largo, dato_yc + dato_alto / 2, fill=dato_col, outline="")
                dato_canvas_m.create_text(dato_m_izq + dato_largo + 6, dato_yc, text=str(dato_val), anchor="w", fill=self.text_dark, font=("Segoe UI", 8, "bold"))

        def seleccionar_escenario(dato_nombre_esc):
            for dato_k, dato_b in dato_botones_esc.items():
                if dato_k == dato_nombre_esc:
                    dato_b.config(bg=self.accent_rose, fg="#FFFFFF")
                else:
                    dato_b.config(bg=self.bg_soft, fg=self.text_dark)

            dato_d = self.escenarios[dato_nombre_esc]
            dato_lbl_metricas.config(
                text=f"{dato_nombre_esc}  ->  Pasadas: {dato_d['pasadas']}   |   Comparaciones: {dato_d['comparaciones']}   |   Intercambios: {dato_d['intercambios']}"
            )
            dato_listbox.delete(0, "end")
            for dato_idx, dato_p in enumerate(dato_d["ordenado"]):
                dato_listbox.insert("end", f"  #{dato_idx + 1}   {dato_p['nombre']}   -   S/ {dato_p['ingreso']}   ({dato_p['unidades']} u.)")
            dibujar_metricas()

        for dato_nombre_esc in self.escenarios:
            dato_b = self._crear_boton_estilizado(
                dato_fila_btns,
                dato_nombre_esc,
                lambda dato_n=dato_nombre_esc: seleccionar_escenario(dato_n),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=14,
                pady=6,
            )
            dato_b.pack(side="left", padx=(0, 8))
            dato_botones_esc[dato_nombre_esc] = dato_b

        dato_canvas_m.bind("<Configure>", dibujar_metricas)
        seleccionar_escenario("Original")

        return dato_frame

    def _crear_seccion_interpretacion(self, dato_parent):
        dato_frame = tk.Frame(dato_parent, bg=self.bg_main)

        dato_card = tk.Frame(
            dato_frame,
            bg=self.bg_card,
            padx=22,
            pady=20,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        dato_card.pack(fill="both", expand=True)

        tk.Label(
            dato_card,
            text="6. Interpretacion de Resultados",
            font=("Segoe UI", 13, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 12))

        dato_puntos = [
            (
                "Rentabilidad vs. unidades vendidas:",
                "Sopa de quinua es el plato mas vendido (70 unidades), pero genera S/ 280. En cambio, Lomo saltado lidera en ingresos con S/ 500 (50 unidades), confirmando que vender mas unidades no siempre deja mas dinero.",
            ),
            (
                "Desempate en el ranking:",
                "En empates de ingreso (Aji de gallina y Pollo broaster con S/ 360; Chairo y Trucha frita con S/ 300), se ubica primero el plato con mayor cantidad de unidades vendidas.",
            ),
            (
                "Promedio y primer plato bajo S/ 250:",
                f"El ingreso total es S/ {self.stats['total_ingreso']} y el promedio por plato es S/ {self.stats['promedio']:.2f} ({self.stats['sobre_promedio']} platos lo superan). El primer plato del ranking con ingreso menor a S/ 250 es Tallarin saltado (S/ 210).",
            ),
            (
                "Trabajo del algoritmo con bandera:",
                "Si la lista ya viene ordenada, la bandera detiene el algoritmo en 1 sola pasada sin intercambios; si viene invertida, realiza el maximo de pasadas, comparaciones e intercambios.",
            ),
        ]

        for dato_titulo, dato_desc in dato_puntos:
            tk.Label(dato_card, text=f"- {dato_titulo}", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card).pack(anchor="w", pady=(6, 2))
            tk.Label(dato_card, text=dato_desc, font=("Segoe UI", 10), fg=self.text_dark, bg=self.bg_card, wraplength=980, justify="left").pack(anchor="w", padx=(14, 4))

        return dato_frame


if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = VentanaComedorFemenina(dato_root)
    dato_root.mainloop()
