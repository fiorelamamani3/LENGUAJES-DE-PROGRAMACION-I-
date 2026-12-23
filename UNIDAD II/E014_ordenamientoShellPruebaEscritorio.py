import tkinter as tk
from tkinter import ttk, messagebox

# ---------- Colores ----------
CONST_COLOR_NORMAL = "#B0BEC5"     # gris: fuera del subgrupo actual
CONST_COLOR_GRUPO = "#64B5F6"      # azul: elementos del subgrupo (separados por gap)
CONST_COLOR_TOMAR = "#FFD54F"      # amarillo: elemento i que se toma (temp)
CONST_COLOR_COMPARA = "#EF5350"    # rojo: elemento arr[j-gap] que se compara
CONST_COLOR_HUECO = "#FFA726"      # naranja: posición j (hueco)
CONST_COLOR_DESPLAZA = "#AB47BC"   # morado: elemento desplazado
CONST_COLOR_INSERTA = "#66BB6A"    # verde: temp insertado / ordenado


# ---------- Lógica: genera todos los pasos del algoritmo ----------
def generar_pasos(dato_datos):
    dato_arr = dato_datos[:]
    dato_n = len(dato_arr)
    dato_pasos = []

    def agregar(dato_msg, dato_kind="info", gap=None, dato_i=None, dato_j=None, dato_temp=None, dato_comp=()):
        dato_pasos.append({
            "arr": dato_arr[:], "msg": dato_msg, "kind": dato_kind,
            "gap": gap, "i": dato_i, "j": dato_j, "temp": dato_temp, "comp": dato_comp,
        })

    agregar("Arreglo original: " + " ".join(map(str, dato_arr)))

    gap = dato_n // 2
    while gap > 0:
        agregar(f"=== Nuevo incremento: gap = {gap} ===", gap=gap)

        for dato_i in range(gap, dato_n):
            dato_temp = dato_arr[dato_i]
            dato_j = dato_i
            agregar(f"i = {dato_i}: se guarda temp = arr[{dato_i}] = {dato_temp}",
                    "tomar", gap, dato_i, dato_j, dato_temp)

            while dato_j >= gap:
                agregar(f"Comparar arr[{dato_j - gap}] = {dato_arr[dato_j - gap]} con temp = {dato_temp}",
                        "comparar", gap, dato_i, dato_j, dato_temp, (dato_j - gap, dato_j))
                if dato_arr[dato_j - gap] > dato_temp:
                    dato_valor = dato_arr[dato_j - gap]
                    dato_arr[dato_j] = dato_valor
                    agregar(f"{dato_valor} > {dato_temp}: se desplaza {dato_valor} de la posición "
                            f"{dato_j - gap} a la {dato_j}",
                            "desplazar", gap, dato_i, dato_j, dato_temp, (dato_j - gap, dato_j))
                    dato_j -= gap
                else:
                    agregar(f"{dato_arr[dato_j - gap]} no es mayor que {dato_temp}: se detiene",
                            "detener", gap, dato_i, dato_j, dato_temp, (dato_j - gap, dato_j))
                    break

            dato_arr[dato_j] = dato_temp
            agregar(f"Se inserta temp = {dato_temp} en la posición {dato_j}",
                    "insertar", gap, dato_i, dato_j, dato_temp, (dato_j,))

        gap //= 2

    agregar("¡Arreglo ordenado! " + " ".join(map(str, dato_arr)), "fin")
    return dato_pasos


# ---------- Interfaz ----------
class AppShell:
    ANCHO, ALTO = 800, 380

    def __init__(self, dato_root):
        self.root = dato_root
        dato_root.title("Ordenación Shell - paso a paso")
        dato_root.resizable(False, False)

        self.pasos = []
        self.indice = 0
        self.auto = False
        self.after_id = None

        # Entrada de datos
        dato_top = ttk.Frame(dato_root, padding=8)
        dato_top.pack(fill="x")
        ttk.Label(dato_top, text="Datos (separados por espacio):").pack(side="left")
        self.entrada = ttk.Entry(dato_top, width=30)
        self.entrada.insert(0, "64 25 12 22 11")
        self.entrada.pack(side="left", padx=6)
        ttk.Button(dato_top, text="Cargar", command=self.cargar).pack(side="left")

        # Canvas
        self.canvas = tk.Canvas(dato_root, width=self.ANCHO, height=self.ALTO,
                                bg="white", highlightthickness=1,
                                highlightbackground="#999")
        self.canvas.pack(padx=8)

        # Información del paso
        self.lbl_info = ttk.Label(dato_root, text="", font=("Segoe UI", 11, "bold"),
                                  wraplength=780)
        self.lbl_info.pack(pady=(6, 0))
        self.lbl_vars = ttk.Label(dato_root, text="", font=("Consolas", 10))
        self.lbl_vars.pack()
        self.lbl_paso = ttk.Label(dato_root, text="")
        self.lbl_paso.pack()

        # Botones
        dato_bar = ttk.Frame(dato_root, padding=6)
        dato_bar.pack()
        ttk.Button(dato_bar, text="⏮ Reiniciar", command=self.reiniciar).grid(row=0, column=0, padx=3)
        ttk.Button(dato_bar, text="◀ Anterior", command=self.anterior).grid(row=0, column=1, padx=3)
        ttk.Button(dato_bar, text="Siguiente ▶", command=self.siguiente).grid(row=0, column=2, padx=3)
        self.btn_auto = ttk.Button(dato_bar, text="▶ Reproducir", command=self.alternar_auto)
        self.btn_auto.grid(row=0, column=3, padx=3)
        ttk.Label(dato_bar, text="Velocidad:").grid(row=0, column=4, padx=(12, 2))
        self.velocidad = tk.Scale(dato_bar, from_=200, to=2000, orient="horizontal",
                                  length=120, showvalue=False)
        self.velocidad.set(900)
        self.velocidad.grid(row=0, column=5)
        ttk.Label(dato_bar, text="(ms)").grid(row=0, column=6)

        # Registro de pasos
        dato_frame_log = ttk.Frame(dato_root, padding=(8, 0, 8, 8))
        dato_frame_log.pack(fill="both")
        self.log = tk.Listbox(dato_frame_log, height=6, font=("Consolas", 9))
        dato_sb = ttk.Scrollbar(dato_frame_log, command=self.log.yview)
        self.log.config(yscrollcommand=dato_sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        dato_sb.pack(side="right", fill="y")

        # Leyenda
        dato_leyenda = ttk.Frame(dato_root, padding=(8, 0, 8, 8))
        dato_leyenda.pack()
        for dato_color, dato_txt in [(CONST_COLOR_GRUPO, "Subgrupo"), (CONST_COLOR_TOMAR, "temp (i)"),
                           (CONST_COLOR_COMPARA, "Comparado"), (CONST_COLOR_HUECO, "Posición j"),
                           (CONST_COLOR_DESPLAZA, "Desplazado"), (CONST_COLOR_INSERTA, "Insertado")]:
            tk.Label(dato_leyenda, bg=dato_color, width=2).pack(side="left", padx=(6, 2))
            ttk.Label(dato_leyenda, text=dato_txt).pack(side="left")

        self.cargar()

    # ----- Control -----
    def cargar(self):
        try:
            dato_datos = [int(dato_x) for dato_x in self.entrada.get().split()]
            if len(dato_datos) < 2:
                raise ValueError
            if any(dato_d < 0 for dato_d in dato_datos):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa al menos 2 números enteros "
                                          "positivos separados por espacios.")
            return
        self.detener_auto()
        self.pasos = generar_pasos(dato_datos)
        self.indice = 0
        self.log.delete(0, "end")
        self.mostrar()

    def reiniciar(self):
        self.detener_auto()
        self.indice = 0
        self.mostrar()

    def siguiente(self):
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
        else:
            self.detener_auto()

    def anterior(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar()

    def alternar_auto(self):
        if self.auto:
            self.detener_auto()
        else:
            if self.indice >= len(self.pasos) - 1:
                self.indice = 0
            self.auto = True
            self.btn_auto.config(text="⏸ Pausar")
            self.ciclo_auto()

    def ciclo_auto(self):
        if not self.auto:
            return
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
            self.after_id = self.root.after(self.velocidad.get(), self.ciclo_auto)
        else:
            self.detener_auto()

    def detener_auto(self):
        self.auto = False
        self.btn_auto.config(text="▶ Reproducir")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    # ----- Dibujo -----
    def mostrar(self):
        dato_p = self.pasos[self.indice]
        self.dibujar(dato_p)

        self.lbl_info.config(text=dato_p["msg"])
        gap = dato_p["gap"] if dato_p["gap"] is not None else "-"
        dato_i = dato_p["i"] if dato_p["i"] is not None else "-"
        dato_j = dato_p["j"] if dato_p["j"] is not None else "-"
        dato_temp = dato_p["temp"] if dato_p["temp"] is not None else "-"
        self.lbl_vars.config(text=f"gap = {gap}   i = {dato_i}   j = {dato_j}   temp = {dato_temp}")
        self.lbl_paso.config(text=f"Paso {self.indice} de {len(self.pasos) - 1}")

        # Registro acumulado hasta el paso actual
        self.log.delete(0, "end")
        for dato_k in range(self.indice + 1):
            self.log.insert("end", f"{dato_k:>3}. {self.pasos[dato_k]['msg']}")
        self.log.see("end")

    def color_barra(self, dato_idx, dato_p):
        dato_kind, gap, dato_i, dato_j, dato_comp = dato_p["kind"], dato_p["gap"], dato_p["i"], dato_p["j"], dato_p["comp"]

        if dato_kind == "fin":
            return CONST_COLOR_INSERTA
        if gap is None:
            return CONST_COLOR_NORMAL

        dato_color = CONST_COLOR_NORMAL
        # Subgrupo del incremento actual (mismo residuo que i)
        if dato_i is not None and dato_idx % gap == dato_i % gap:
            dato_color = CONST_COLOR_GRUPO

        if dato_kind == "tomar" and dato_idx == dato_i:
            dato_color = CONST_COLOR_TOMAR
        elif dato_kind == "comparar":
            if dato_idx == dato_comp[0]:
                dato_color = CONST_COLOR_COMPARA
            elif dato_idx == dato_comp[1]:
                dato_color = CONST_COLOR_HUECO
        elif dato_kind == "desplazar":
            if dato_idx == dato_comp[1]:
                dato_color = CONST_COLOR_DESPLAZA
            elif dato_idx == dato_comp[0]:
                dato_color = CONST_COLOR_HUECO
        elif dato_kind == "detener":
            if dato_idx == dato_comp[0]:
                dato_color = CONST_COLOR_COMPARA
            elif dato_idx == dato_comp[1]:
                dato_color = CONST_COLOR_HUECO
        elif dato_kind == "insertar" and dato_idx == dato_comp[0]:
            dato_color = CONST_COLOR_INSERTA
        return dato_color

    def dibujar(self, dato_p):
        dato_c = self.canvas
        dato_c.delete("all")
        dato_arr = dato_p["arr"]
        dato_n = len(dato_arr)
        dato_maximo = max(max(dato_arr), 1)

        dato_margen_izq, dato_margen_der = 30, 150       # espacio a la derecha para temp
        dato_base_y = self.ALTO - 40
        dato_alto_max = self.ALTO - 110
        dato_area = self.ANCHO - dato_margen_izq - dato_margen_der
        dato_ancho_slot = dato_area / dato_n
        dato_ancho_barra = min(dato_ancho_slot * 0.7, 90)

        # Línea base
        dato_c.create_line(dato_margen_izq - 10, dato_base_y, dato_margen_izq + dato_area, dato_base_y, fill="#555")

        for dato_idx, dato_val in enumerate(dato_arr):
            dato_x_centro = dato_margen_izq + dato_ancho_slot * dato_idx + dato_ancho_slot / 2
            dato_x1, dato_x2 = dato_x_centro - dato_ancho_barra / 2, dato_x_centro + dato_ancho_barra / 2
            dato_h = max(10, (dato_val / dato_maximo) * dato_alto_max)
            dato_y1 = dato_base_y - dato_h
            dato_c.create_rectangle(dato_x1, dato_y1, dato_x2, dato_base_y,
                               fill=self.color_barra(dato_idx, dato_p), outline="#37474F", width=2)
            dato_c.create_text(dato_x_centro, dato_y1 - 12, text=str(dato_val), font=("Segoe UI", 12, "bold"))
            dato_c.create_text(dato_x_centro, dato_base_y + 16, text=f"[{dato_idx}]", font=("Consolas", 10))

        # Flechas / marcas de i y j
        if dato_p["i"] is not None and dato_p["kind"] != "fin":
            self.marca(dato_p["i"], "i", "#F9A825", dato_margen_izq, dato_ancho_slot, dato_base_y + 32)
        if dato_p["j"] is not None and dato_p["kind"] in ("comparar", "desplazar", "detener", "insertar"):
            dato_pos = dato_p["comp"][0] if dato_p["kind"] == "insertar" else dato_p["j"]
            self.marca(dato_pos, "j", "#EF6C00", dato_margen_izq, dato_ancho_slot, dato_base_y + 32, desplazar=14)

        # Recuadro de temp
        if dato_p["temp"] is not None and dato_p["kind"] != "fin":
            dato_tx = dato_margen_izq + dato_area + 40
            dato_ht = max(10, (dato_p["temp"] / dato_maximo) * dato_alto_max)
            dato_c.create_text(dato_tx + 35, 25, text="temp", font=("Segoe UI", 11, "bold"))
            dato_c.create_rectangle(dato_tx, dato_base_y - dato_ht, dato_tx + 70, dato_base_y,
                               fill=CONST_COLOR_TOMAR, outline="#37474F", width=2, dash=(4, 2))
            dato_c.create_text(dato_tx + 35, dato_base_y - dato_ht - 12, text=str(dato_p["temp"]),
                          font=("Segoe UI", 12, "bold"))

        # Título del gap
        if dato_p["gap"] is not None:
            dato_c.create_text(10, 12, anchor="w", text=f"Incremento (gap) = {dato_p['gap']}",
                          font=("Segoe UI", 12, "bold"), fill="#1565C0")

    def marca(self, dato_idx, dato_texto, dato_color, dato_margen_izq, dato_ancho_slot, dato_y, desplazar=0):
        dato_x = dato_margen_izq + dato_ancho_slot * dato_idx + dato_ancho_slot / 2 + desplazar
        self.canvas.create_text(dato_x, dato_y, text=f"▲{dato_texto}", fill=dato_color,
                                font=("Segoe UI", 10, "bold"))


if __name__ == "__main__":
    dato_root = tk.Tk()
    AppShell(dato_root)
    dato_root.mainloop()
