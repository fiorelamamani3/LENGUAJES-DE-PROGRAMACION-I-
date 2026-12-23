import tkinter as tk
from tkinter import messagebox
import random

# --- PALETA PASTEL & AESTHETIC ---
CONST_BG_MAIN = "#F5F3FF"        # Lavanda ultra claro (Fondo principal)
CONST_BG_CARD = "#FFFFFF"        # Blanco puro (Tarjetas)
CONST_BG_SOFT_BLUE = "#E0F2FE"   # Azul cielo pastel (Inputs y detalles)
CONST_BG_SOFT_PURPLE = "#EDE9FE" # Lila suave (Celdas)

CONST_PURPLE_PRIMARY = "#7C3AED" # Morado elegante
CONST_PURPLE_PASTEL = "#A78BFA"  # Lila pastel (Botones)
CONST_BLUE_PASTEL = "#38BDF8"    # Azul celeste vibrante
CONST_PINK_PASTEL = "#F472B6"    # Rosa suave para acentos
CONST_MINT_SUCCESS = "#10B981"   # Verde esmeralda pastel (Encontrado)
CONST_YELLOW_SCAN = "#FBBF24"    # Ámbar suave (Evaluando)
CONST_CORAL_ERROR = "#F43F5E"    # Coral (No encontrado)

CONST_TEXT_DARK = "#1E1B4B"      # Azul/Morado oscuro muy legible
CONST_TEXT_MUTED = "#6B7280"     # Gris suave para subtítulos

class BotonPastel(tk.Canvas):
    """Botón personalizado con esquinas redondeadas estilo píldora."""
    def __init__(self, dato_parent, text, dato_bg_color, dato_hover_color, command, width=130, height=36, dato_fg_color="#FFFFFF"):
        super().__init__(dato_parent, width=width, height=height, bg=dato_parent["bg"], highlightthickness=0, cursor="hand2")
        self.command = command
        self.bg_color = dato_bg_color
        self.hover_color = dato_hover_color
        self.fg_color = dato_fg_color
        self.text = text
        self.w = width
        self.h = height

        self.rect = self._dibujar_pildora(2, 2, width-2, height-2, radius=16, fill=dato_bg_color)
        self.txt = self.create_text(width/2, height/2, text=text, fill=dato_fg_color, font=("Segoe UI", 9, "bold"))

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _dibujar_pildora(self, dato_x1, dato_y1, dato_x2, dato_y2, radius=18, **dato_kwargs):
        dato_points = [
            dato_x1+radius, dato_y1, dato_x1+radius, dato_y1, dato_x2-radius, dato_y1, dato_x2-radius, dato_y1,
            dato_x2, dato_y1, dato_x2, dato_y1+radius, dato_x2, dato_y1+radius, dato_x2, dato_y2-radius,
            dato_x2, dato_y2-radius, dato_x2, dato_y2, dato_x2-radius, dato_y2, dato_x2-radius, dato_y2,
            dato_x1+radius, dato_y2, dato_x1+radius, dato_y2, dato_x1, dato_y2, dato_x1, dato_y2-radius,
            dato_x1, dato_y2-radius, dato_x1, dato_y1+radius, dato_x1, dato_y1+radius, dato_x1, dato_y1
        ]
        return self.create_polygon(dato_points, smooth=True, **dato_kwargs)

    def _on_enter(self, dato_e):
        self.itemconfig(self.rect, fill=self.hover_color)

    def _on_leave(self, dato_e):
        self.itemconfig(self.rect, fill=self.bg_color)

    def _on_click(self, dato_e):
        if self.command:
            self.command()


class BuscadorPastelApp:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("✨ Buscador Secuencial — Estilo Pastel ✨")
        self.root.geometry("940x760")
        self.root.configure(bg=CONST_BG_MAIN)
        self.root.resizable(False, False)

        self.arreglo = []
        self.cajas_elementos = []
        self.historial_busquedas = []
        self.buscando = False

        self._construir_interfaz()

    def _construir_interfaz(self):
        # --- ENCABEZADO ---
        dato_header = tk.Frame(self.root, bg=CONST_BG_MAIN)
        dato_header.pack(fill="x", pady=(15, 5), padx=30)

        tk.Label(
            dato_header, text="Visualizador de Búsqueda Lineal", 
            font=("Segoe UI", 18, "bold"), bg=CONST_BG_MAIN, fg=CONST_TEXT_DARK
        ).pack(side="left")

        # Asistente virtual de estado (sin nombres explícitos)
        self.lbl_estado_sistema = tk.Label(
            dato_header, text="● Sistema listo para operar", 
            font=("Segoe UI", 10, "bold"), bg=CONST_BG_CARD, fg=CONST_PURPLE_PRIMARY,
            padx=12, pady=5, highlightbackground=CONST_PURPLE_PASTEL, highlightthickness=1
        )
        self.lbl_estado_sistema.pack(side="right")

        # --- PANEL 1: GESTIÓN DE DATOS Y ESTADÍSTICAS ---
        dato_panel_datos = tk.Frame(self.root, bg=CONST_BG_CARD, highlightbackground=CONST_PURPLE_PASTEL, highlightthickness=1)
        dato_panel_datos.pack(fill="x", padx=30, pady=6)

        tk.Label(
            dato_panel_datos, text="1. Configuración del Arreglo (Clic en cualquier celda para eliminarla individualmente)", 
            font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=6, sticky="w", padx=15, pady=(8, 2))

        tk.Label(dato_panel_datos, text="Valor:", font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=8)

        self.entry_elemento = tk.Entry(
            dato_panel_datos, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=CONST_BG_SOFT_BLUE, fg=CONST_TEXT_DARK, insertbackground=CONST_PURPLE_PRIMARY,
            relief="flat", highlightbackground=CONST_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_elemento.grid(row=1, column=1, padx=4, pady=8, ipady=3)
        self.entry_elemento.bind("<Return>", lambda dato_e: self.agregar_elemento())

        BotonPastel(dato_panel_datos, "+ Agregar", CONST_PURPLE_PASTEL, "#8B5CF6", self.agregar_elemento, width=110).grid(row=1, column=2, padx=4)
        BotonPastel(dato_panel_datos, "🎲 Aleatorio", CONST_BLUE_PASTEL, "#0284C7", self.generar_aleatorio, width=110).grid(row=1, column=3, padx=4)
        BotonPastel(dato_panel_datos, "📊 Ordenar", "#6366F1", "#4F46E5", self.ordenar_arreglo, width=110).grid(row=1, column=4, padx=4)
        BotonPastel(dato_panel_datos, "🗑️ Limpiar", CONST_PINK_PASTEL, "#EC4899", self.limpiar_arreglo, width=110).grid(row=1, column=5, padx=(4, 15))

        # Sub-panel de Estadísticas instantáneas (NUEVA FUNCIÓN 1)
        dato_stats_frame = tk.Frame(dato_panel_datos, bg=CONST_BG_SOFT_PURPLE, padx=10, pady=4)
        dato_stats_frame.grid(row=2, column=0, columnspan=6, sticky="ew", padx=15, pady=(0, 8))
        
        self.lbl_stat_count = tk.Label(dato_stats_frame, text="Elementos: 0", font=("Segoe UI", 8, "bold"), bg=CONST_BG_SOFT_PURPLE, fg=CONST_TEXT_DARK)
        self.lbl_stat_count.pack(side="left", padx=10)
        self.lbl_stat_min = tk.Label(dato_stats_frame, text="Mínimo: -", font=("Segoe UI", 8, "bold"), bg=CONST_BG_SOFT_PURPLE, fg=CONST_TEXT_DARK)
        self.lbl_stat_min.pack(side="left", padx=10)
        self.lbl_stat_max = tk.Label(dato_stats_frame, text="Máximo: -", font=("Segoe UI", 8, "bold"), bg=CONST_BG_SOFT_PURPLE, fg=CONST_TEXT_DARK)
        self.lbl_stat_max.pack(side="left", padx=10)
        self.lbl_stat_prom = tk.Label(dato_stats_frame, text="Promedio: -", font=("Segoe UI", 8, "bold"), bg=CONST_BG_SOFT_PURPLE, fg=CONST_TEXT_DARK)
        self.lbl_stat_prom.pack(side="left", padx=10)

        # --- PANEL 2: VISUALIZACIÓN DEL ARREGLO ---
        dato_panel_visual = tk.Frame(self.root, bg=CONST_BG_CARD, highlightbackground=CONST_BLUE_PASTEL, highlightthickness=1)
        dato_panel_visual.pack(fill="x", padx=30, pady=6)

        tk.Label(
            dato_panel_visual, text="2. Memoria Activa", 
            font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 2))

        self.frame_arreglo = tk.Frame(dato_panel_visual, bg=CONST_BG_CARD, height=105)
        self.frame_arreglo.pack(fill="x", padx=15, pady=8)
        self.frame_arreglo.pack_propagate(False)

        self._mostrar_placeholder_vacio()

        # --- PANEL 3: CONTROLES DE BÚSQUEDA ---
        dato_panel_busqueda = tk.Frame(self.root, bg=CONST_BG_CARD, highlightbackground=CONST_PURPLE_PASTEL, highlightthickness=1)
        dato_panel_busqueda.pack(fill="x", padx=30, pady=6)

        tk.Label(
            dato_panel_busqueda, text="3. Ejecución de Búsqueda Secuencial", 
            font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=5, sticky="w", padx=15, pady=(8, 2))

        tk.Label(dato_panel_busqueda, text="Valor a buscar:", font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=10)

        self.entry_buscar = tk.Entry(
            dato_panel_busqueda, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=CONST_BG_SOFT_BLUE, fg=CONST_TEXT_DARK, insertbackground=CONST_PURPLE_PRIMARY,
            relief="flat", highlightbackground=CONST_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_buscar.grid(row=1, column=1, padx=4, pady=10, ipady=3)
        self.entry_buscar.bind("<Return>", lambda dato_e: self.iniciar_busqueda())

        BotonPastel(dato_panel_busqueda, "🚀 Iniciar Búsqueda", CONST_PURPLE_PRIMARY, "#6D28D9", self.iniciar_busqueda, width=150).grid(row=1, column=2, padx=10)

        tk.Label(dato_panel_busqueda, text="Velocidad (ms):", font=("Segoe UI", 8, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED).grid(row=1, column=3, padx=(15, 4))
        
        self.velocidad = tk.Scale(
            dato_panel_busqueda, from_=800, to=100, orient="horizontal", showvalue=False,
            bg=CONST_BG_CARD, troughcolor=CONST_BG_SOFT_PURPLE, activebackground=CONST_PINK_PASTEL,
            highlightthickness=0, length=120
        )
        self.velocidad.set(400)
        self.velocidad.grid(row=1, column=4, padx=4)

        # --- PANEL 4: RESULTADOS Y MÉTRICAS (Similares a tu C++) ---
        dato_panel_resultados = tk.Frame(self.root, bg=CONST_BG_CARD, highlightbackground=CONST_PINK_PASTEL, highlightthickness=1)
        dato_panel_resultados.pack(fill="x", padx=30, pady=6)

        tk.Label(
            dato_panel_resultados, text="4. Reporte y Métricas de Ejecución", 
            font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 4))

        dato_metrics_frame = tk.Frame(dato_panel_resultados, bg=CONST_BG_CARD)
        dato_metrics_frame.pack(fill="x", padx=12, pady=(0, 8))

        self.lbl_estado = self._crear_tarjeta_metrica(dato_metrics_frame, "ESTADO", "En espera", CONST_TEXT_MUTED, CONST_BG_SOFT_PURPLE)
        self.lbl_indice = self._crear_tarjeta_metrica(dato_metrics_frame, "ÍNDICE (i)", "-", CONST_PURPLE_PRIMARY, CONST_BG_SOFT_BLUE)
        self.lbl_iteracion = self._crear_tarjeta_metrica(dato_metrics_frame, "ITERACIÓN", "0", "#0284C7", CONST_BG_SOFT_PURPLE)
        self.lbl_contenido = self._crear_tarjeta_metrica(dato_metrics_frame, "CONTENIDO", "-", "#DB2777", CONST_BG_SOFT_BLUE)

        # --- PANEL 5: HISTORIAL DE BÚSQUEDAS (NUEVA FUNCIÓN 2) ---
        dato_panel_historial = tk.Frame(self.root, bg=CONST_BG_CARD, highlightbackground=CONST_BLUE_PASTEL, highlightthickness=1)
        dato_panel_historial.pack(fill="both", expand=True, padx=30, pady=(6, 15))

        tk.Label(
            dato_panel_historial, text="5. Historial de Búsquedas Recientes", 
            font=("Segoe UI", 9, "bold"), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(6, 2))

        # Listbox con scroll para ver el historial
        dato_hist_container = tk.Frame(dato_panel_historial, bg=CONST_BG_CARD)
        dato_hist_container.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        self.listbox_historial = tk.Listbox(
            dato_hist_container, font=("Consolas", 9), bg=CONST_BG_MAIN, fg=CONST_TEXT_DARK,
            relief="flat", highlightthickness=1, highlightbackground=CONST_BG_SOFT_PURPLE, height=4
        )
        self.listbox_historial.pack(side="left", fill="both", expand=True)

        dato_scrollbar = tk.Scrollbar(dato_hist_container, orient="vertical", command=self.listbox_historial.yview)
        dato_scrollbar.pack(side="right", fill="y")
        self.listbox_historial.config(yscrollcommand=dato_scrollbar.set)

    def _crear_tarjeta_metrica(self, dato_parent, dato_titulo, dato_valor_inicial, dato_color_valor, dato_bg_tarjeta):
        dato_card = tk.Frame(dato_parent, bg=dato_bg_tarjeta, padx=10, pady=8, highlightbackground="#E2E8F0", highlightthickness=1)
        dato_card.pack(side="left", expand=True, fill="both", padx=4)
        
        tk.Label(dato_card, text=dato_titulo, font=("Segoe UI", 8, "bold"), bg=dato_bg_tarjeta, fg=CONST_TEXT_MUTED).pack()
        dato_lbl_val = tk.Label(dato_card, text=dato_valor_inicial, font=("Consolas", 11, "bold"), bg=dato_bg_tarjeta, fg=dato_color_valor)
        dato_lbl_val.pack(pady=(3, 0))
        return dato_lbl_val

    def _mostrar_placeholder_vacio(self):
        tk.Label(
            self.frame_arreglo, text="[ El arreglo está vacío. Agrega valores o genera un conjunto aleatorio ]", 
            font=("Consolas", 9), bg=CONST_BG_CARD, fg=CONST_TEXT_MUTED
        ).pack(expand=True)

    def actualizar_estadisticas(self):
        if not self.arreglo:
            self.lbl_stat_count.config(text="Elementos: 0")
            self.lbl_stat_min.config(text="Mínimo: -")
            self.lbl_stat_max.config(text="Máximo: -")
            self.lbl_stat_prom.config(text="Promedio: -")
        else:
            dato_n = len(self.arreglo)
            self.lbl_stat_count.config(text=f"Elementos: {dato_n}")
            self.lbl_stat_min.config(text=f"Mínimo: {min(self.arreglo)}")
            self.lbl_stat_max.config(text=f"Máximo: {max(self.arreglo)}")
            self.lbl_stat_prom.config(text=f"Promedio: {sum(self.arreglo)/dato_n:.1f}")

    # --- LÓGICA DEL ARREGLO ---
    def agregar_elemento(self):
        if self.buscando: return
        dato_val_str = self.entry_elemento.get().strip()
        if not dato_val_str: return
        try:
            dato_val = int(dato_val_str)
            if len(self.arreglo) >= 15:
                messagebox.showwarning("Límite sugerido", "Se recomiendan máximo 15 elementos para una visualización fluida.")
                return
            self.arreglo.append(dato_val)
            self.entry_elemento.delete(0, tk.END)
            self.dibujar_arreglo()
            self.actualizar_estadisticas()
            self.resetear_metricas()
        except ValueError:
            messagebox.showerror("Error de formato", "Ingrese un número entero válido.")

    def generar_aleatorio(self):
        if self.buscando: return
        dato_cantidad = random.randint(8, 12)
        self.arreglo = [random.randint(1, 99) for _ in range(dato_cantidad)]
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def ordenar_arreglo(self):
        if self.buscando or not self.arreglo: return
        self.arreglo.sort()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def limpiar_arreglo(self):
        if self.buscando: return
        self.arreglo.clear()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def eliminar_indice(self, dato_idx):
        if self.buscando: return
        self.arreglo.pop(dato_idx)
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def dibujar_arreglo(self):
        for dato_widget in self.frame_arreglo.winfo_children():
            dato_widget.destroy()
        self.cajas_elementos.clear()

        if not self.arreglo:
            self._mostrar_placeholder_vacio()
            return

        dato_contenedor = tk.Frame(self.frame_arreglo, bg=CONST_BG_CARD)
        dato_contenedor.pack(expand=True)

        for dato_idx, dato_num in enumerate(self.arreglo):
            dato_bg_celda = CONST_BG_SOFT_PURPLE if dato_idx % 2 == 0 else CONST_BG_SOFT_BLUE
            dato_borde_celda = CONST_PURPLE_PASTEL if dato_idx % 2 == 0 else CONST_BLUE_PASTEL

            dato_celda = tk.Frame(dato_contenedor, bg=dato_bg_celda, highlightthickness=1, highlightbackground=dato_borde_celda, cursor="hand2")
            dato_celda.pack(side="left", padx=4)

            dato_lbl_num = tk.Label(dato_celda, text=str(dato_num), font=("Consolas", 12, "bold"), bg=dato_bg_celda, fg=CONST_TEXT_DARK, width=3, pady=6)
            dato_lbl_num.pack()

            dato_lbl_idx = tk.Label(dato_celda, text=f"[{dato_idx}]", font=("Consolas", 8, "bold"), bg="#FFFFFF", fg=CONST_TEXT_MUTED, width=5)
            dato_lbl_idx.pack()

            dato_celda.bind("<Button-1>", lambda dato_e, i=dato_idx: self.eliminar_indice(i))
            dato_lbl_num.bind("<Button-1>", lambda dato_e, i=dato_idx: self.eliminar_indice(i))
            dato_lbl_idx.bind("<Button-1>", lambda dato_e, i=dato_idx: self.eliminar_indice(i))

            self.cajas_elementos.append((dato_celda, dato_lbl_num, dato_bg_celda, dato_borde_celda))

    def resetear_metricas(self):
        self.lbl_estado.config(text="En espera", fg=CONST_TEXT_MUTED)
        self.lbl_indice.config(text="-")
        self.lbl_iteracion.config(text="0")
        self.lbl_contenido.config(text="-")

    # --- ALGORITMO DE BÚSQUEDA ---
    def iniciar_busqueda(self):
        if self.buscando: return
        if not self.arreglo:
            messagebox.showwarning("Arreglo vacío", "Agregue elementos antes de realizar una búsqueda.")
            return

        dato_val_str = self.entry_buscar.get().strip()
        try:
            dato_valor_buscado = int(dato_val_str)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero válido para buscar.")
            return

        for dato_celda, dato_lbl_num, dato_bg_orig, dato_borde_orig in self.cajas_elementos:
            dato_celda.config(highlightbackground=dato_borde_orig, bg=dato_bg_orig)
            dato_lbl_num.config(bg=dato_bg_orig, fg=CONST_TEXT_DARK)

        self.buscando = True
        self.lbl_estado.config(text="Buscando...", fg="#D97706")
        self.lbl_estado_sistema.config(text="● Ejecutando búsqueda lineal...", fg="#D97706")
        self._paso_busqueda(i=0, iteracion=0, valor=dato_valor_buscado)

    def _paso_busqueda(self, i, iteracion, valor):
        if i >= len(self.arreglo):
            self.lbl_estado.config(text=f"No encontrado ({valor})", fg=CONST_CORAL_ERROR)
            self.lbl_estado_sistema.config(text="● Búsqueda finalizada: Sin coincidencias", fg=CONST_CORAL_ERROR)
            self.lbl_indice.config(text="-1")
            self.lbl_iteracion.config(text=str(iteracion))
            self.lbl_contenido.config(text="N/A")
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ No encontrado (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return

        iteracion += 1
        self.lbl_iteracion.config(text=str(iteracion))
        self.lbl_indice.config(text=str(i))
        self.lbl_contenido.config(text=f"arreglo[{i}] = {self.arreglo[i]}")

        dato_celda_actual, dato_lbl_actual, _, _ = self.cajas_elementos[i]
        dato_celda_actual.config(highlightbackground=CONST_YELLOW_SCAN, bg="#FEF3C7")
        dato_lbl_actual.config(bg="#FEF3C7", fg="#B45309")

        if self.arreglo[i] == valor:
            dato_celda_actual.config(highlightbackground=CONST_MINT_SUCCESS, bg="#D1FAE5")
            dato_lbl_actual.config(bg="#D1FAE5", fg="#047857")
            
            self.lbl_estado.config(text=f"¡Encontrado!", fg=CONST_MINT_SUCCESS)
            self.lbl_estado_sistema.config(text=f"● ¡Valor {valor} localizado en índice {i}!", fg=CONST_MINT_SUCCESS)
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ Encontrado en índice [{i}] (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return
        else:
            dato_delay = self.velocidad.get()
            self.root.after(dato_delay, lambda: self._desmarcar_y_continuar(i, iteracion, valor))

    def _desmarcar_y_continuar(self, i, iteracion, valor):
        dato_celda_prev, dato_lbl_prev, _, _ = self.cajas_elementos[i]
        dato_celda_prev.config(highlightbackground="#CBD5E1", bg="#F8FAFC")
        dato_lbl_prev.config(bg="#F8FAFC", fg="#94A3B8")

        self._paso_busqueda(i + 1, iteracion, valor)

    def actualizar_historial_ui(self):
        self.listbox_historial.delete(0, tk.END)
        for dato_item in self.historial_busquedas:
            self.listbox_historial.insert(tk.END, dato_item)

if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = BuscadorPastelApp(dato_root)
    dato_root.mainloop()
