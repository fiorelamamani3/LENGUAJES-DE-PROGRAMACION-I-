import random
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import openpyxl

# Lista global para almacenar los registros activos (hasta 10)
dato_registros = []
dato_ultimo_resultado_texto = ""
dato_ultimo_apellido_buscado = ""


# --- DIBUJO Y ANIMACIÓN DE SNOOPY EN CANVAS NATIVO ---
class SnoopyAnimado(tk.Canvas):

  def __init__(self, dato_master, **dato_kwargs):
    super().__init__(
        dato_master, width=120, height=110, highlightthickness=0, **dato_kwargs
    )
    self.oreja_arriba = False
    self.dibujar_snoopy()
    self.animar()

  def dibujar_snoopy(self):
    self.delete("all")
    # Sombra suave pastel
    self.create_oval(25, 92, 95, 104, fill="#F8C8DC", outline="")

    # Cuerpo / Cuello y collar rojo
    self.create_oval(45, 72, 75, 96, fill="#FFFFFF", outline="#222222", width=2)
    self.create_rectangle(
        47, 73, 73, 79, fill="#E63946", outline="#222222", width=1.5
    )

    # Cabeza (hocico y cráneo)
    self.create_oval(24, 34, 72, 68, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(46, 20, 88, 66, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(32, 36, 78, 65, fill="#FFFFFF", outline="")

    # Nariz negra brillante
    self.create_oval(20, 42, 31, 51, fill="#222222", outline="#222222")
    self.create_oval(22, 44, 25, 46, fill="#FFFFFF", outline="")

    # Sonrisa tierna
    self.create_arc(
        30, 45, 58, 62, start=200, extent=130, style=tk.ARC, width=2
    )

    # Ojito
    self.create_oval(52, 35, 56, 42, fill="#222222", outline="")

    # Oreja animada
    if self.oreja_arriba:
      self.create_oval(
          68, 32, 96, 62, fill="#222222", outline="#222222", width=2
      )
      self.create_text(
          98, 22, text="<3", fill="#FF69B4", font=("Segoe UI", 10, "bold")
      )
    else:
      self.create_oval(
          66, 38, 86, 76, fill="#222222", outline="#222222", width=2
      )

  def animar(self):
    self.oreja_arriba = not self.oreja_arriba
    self.dibujar_snoopy()
    self.after(650, self.animar)


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_por_apellido_paterno(dato_lista_registros, dato_apellido_buscar):
  dato_resultados_texto = ""
  dato_encontrado = 0
  dato_n = len(dato_lista_registros)

  dato_resultados_texto += f"{'iteracion':<12} {'i':<6} {'Apellido Paterno':<18}\n"
  dato_resultados_texto += (
      "------------------------------------------------------------\n"
  )

  for dato_i in range(dato_n):
    dato_iteracion = dato_i + 1
    dato_reg = dato_lista_registros[dato_i]
    dato_paterno_actual = dato_reg["paterno"]

    dato_coincide = dato_paterno_actual.strip().lower() == dato_apellido_buscar.strip().lower()

    if dato_coincide:
      dato_resultados_texto += (
          f"{dato_iteracion:<12} {dato_i:<6} {dato_paterno_actual:<18}    Si\n"
      )
      dato_resultados_texto += "\nElemento encontrado:\n"
      dato_resultados_texto += f"indice: {dato_i}\n"
      dato_resultados_texto += f"iteracion: {dato_iteracion}\n"
      dato_resultados_texto += (
          f"contenido: DNI: {dato_reg['dni']} | Apellidos y Nombres: {dato_reg['paterno']}"
          f" {dato_reg['materno']}, {dato_reg['nombre']}\n"
      )
      dato_encontrado = 1
      break
    else:
      dato_resultados_texto += (
          f"{dato_iteracion:<12} {dato_i:<6} {dato_paterno_actual:<18}    No\n"
      )

  if dato_encontrado == 0:
    dato_resultados_texto += (
        f"\nEl apellido paterno '{dato_apellido_buscar}' no se encuentra en los"
        " registros.\n"
    )

  return dato_resultados_texto


# --- CARGAR EXCEL Y EXTRAER 10 ALEATORIOS ---
def cargar_desde_excel():
  animar_boton(dato_btn_excel, "#E6E6FA", "#FFB6C1")
  dato_ruta_archivo = filedialog.askopenfilename(
      title="Seleccionar archivo Excel",
      filetypes=[("Archivos Excel", "*.xlsx")],
  )
  if not dato_ruta_archivo:
    return

  try:
    dato_wb = openpyxl.load_workbook(dato_ruta_archivo, data_only=True)
    dato_hoja = dato_wb.active
    dato_todos_los_datos = []

    for dato_idx, dato_fila in enumerate(dato_hoja.iter_rows(values_only=True)):
      if not dato_fila or len(dato_fila) < 4:
        continue
      if dato_idx == 0 and str(dato_fila[0]).strip().lower() in ["dni", "codigo", "id"]:
        continue

      dato_dni = str(dato_fila[0]).strip() if dato_fila[0] is not None else ""
      dato_paterno = str(dato_fila[1]).strip() if dato_fila[1] is not None else ""
      dato_materno = str(dato_fila[2]).strip() if dato_fila[2] is not None else ""
      dato_nombre = str(dato_fila[3]).strip() if dato_fila[3] is not None else ""

      if dato_dni and dato_paterno and dato_nombre:
        dato_todos_los_datos.append((dato_dni, dato_paterno, dato_materno, dato_nombre))

    if not dato_todos_los_datos:
      messagebox.showerror(
          "Error",
          "No se encontraron filas validas (Columnas: DNI, Paterno, Materno,"
          " Nombre).",
      )
      return

    dato_cantidad_muestra = min(10, len(dato_todos_los_datos))
    dato_seleccionados = random.sample(dato_todos_los_datos, dato_cantidad_muestra)

    for dato_i in range(10):
      dato_entradas_dni[dato_i].delete(0, tk.END)
      dato_entradas_paterno[dato_i].delete(0, tk.END)
      dato_entradas_materno[dato_i].delete(0, tk.END)
      dato_entradas_nombre[dato_i].delete(0, tk.END)

      if dato_i < len(dato_seleccionados):
        dato_entradas_dni[dato_i].insert(0, dato_seleccionados[dato_i][0])
        dato_entradas_paterno[dato_i].insert(0, dato_seleccionados[dato_i][1])
        dato_entradas_materno[dato_i].insert(0, dato_seleccionados[dato_i][2])
        dato_entradas_nombre[dato_i].insert(0, dato_seleccionados[dato_i][3])

    guardar_registros(silencioso=True)
    messagebox.showinfo(
        "Excel Cargado",
        f"Se leyeron {len(dato_todos_los_datos)} registros y se seleccionaron"
        f" {dato_cantidad_muestra} aleatorios.",
    )
  except Exception as e:
    messagebox.showerror("Error al leer Excel", f"Detalle: {e}")


# --- EXPORTAR RESULTADO DE BÚSQUEDA A PDF ---
def descargar_pdf():
  animar_boton(btn_pdf, "#FFD1DC", "#D8BFD8")
  if not dato_ultimo_resultado_texto:
    messagebox.showwarning(
        "Sin datos", "Primero realice una busqueda para poder descargar el PDF."
    )
    return

  dato_ruta_guardado = filedialog.asksaveasfilename(
      defaultextension=".pdf",
      filetypes=[("Archivo PDF", "*.pdf")],
      initialfile=f"Busqueda_{dato_ultimo_apellido_buscado}.pdf",
      title="Guardar reporte en PDF",
  )
  if not dato_ruta_guardado:
    return

  try:
    dato_pdf = FPDF()
    dato_pdf.add_page()

    dato_pdf.set_fill_color(255, 228, 225)
    dato_pdf.set_text_color(138, 43, 226)
    dato_pdf.set_font("Arial", "B", 15)
    dato_pdf.cell(
        0,
        12,
        "Reporte de Busqueda Secuencial",
        ln=True,
        align="C",
        fill=True,
    )
    dato_pdf.ln(6)

    dato_pdf.set_text_color(40, 40, 40)
    dato_pdf.set_font("Courier", size=10)

    for dato_linea in dato_ultimo_resultado_texto.split("\n"):
      dato_linea_segura = dato_linea.encode("latin-1", "replace").decode("latin-1")
      dato_pdf.cell(0, 6, dato_linea_segura, ln=True)

    dato_pdf.output(dato_ruta_guardado)
    messagebox.showinfo(
        "PDF Guardado", "El reporte PDF se descargo correctamente."
    )
  except Exception as e:
    messagebox.showerror("Error", f"No se pudo generar el PDF: {e}")


# --- ANIMACIONES DE INTERFAZ ---
def animar_boton(dato_btn, dato_color_original, dato_color_animacion):
  dato_btn.config(bg=dato_color_animacion)
  dato_root.after(120, lambda: dato_btn.config(bg="#FFFFFF"))
  dato_root.after(240, lambda: dato_btn.config(bg=dato_color_original))


def mostrar_texto_animado(dato_texto_completo, dato_index=0):
  if dato_index == 0:
    txt_resultado.config(state=tk.NORMAL)
    txt_resultado.delete("1.0", tk.END)

  if dato_index < len(dato_texto_completo):
    txt_resultado.insert(tk.END, dato_texto_completo[dato_index])
    txt_resultado.see(tk.END)
    dato_root.after(4, lambda: mostrar_texto_animado(dato_texto_completo, dato_index + 1))
  else:
    txt_resultado.config(state=tk.DISABLED)


# --- GUARDAR Y BUSCAR ---
def guardar_registros(silencioso=False):
  global dato_registros
  dato_registros = []
  if not silencioso:
    animar_boton(btn_guardar, "#D8BFD8", "#FFB6C1")

  for dato_i in range(10):
    dato_dni = dato_entradas_dni[dato_i].get().strip()
    dato_paterno = dato_entradas_paterno[dato_i].get().strip()
    dato_materno = dato_entradas_materno[dato_i].get().strip()
    dato_nombre = dato_entradas_nombre[dato_i].get().strip()

    if dato_dni and dato_paterno and dato_nombre:
      dato_registros.append({
          "dni": dato_dni,
          "paterno": dato_paterno,
          "materno": dato_materno,
          "nombre": dato_nombre,
      })

  if not dato_registros:
    if not silencioso:
      messagebox.showerror("Error", "Debe ingresar al menos un registro valido.")
    return

  if not silencioso:
    messagebox.showinfo(
        "Exito", f"Se guardaron {len(dato_registros)} registros activos."
    )


def ejecutar_busqueda():
  global dato_ultimo_resultado_texto, dato_ultimo_apellido_buscado
  animar_boton(btn_ejecutar, "#D8BFD8", "#FFB6C1")

  if not dato_registros:
    guardar_registros(silencioso=True)
    if not dato_registros:
      messagebox.showwarning(
          "Advertencia", "Cargue un Excel o ingrese datos primero."
      )
      return

  dato_apellido_buscar = entrada_buscar.get().strip()
  if not dato_apellido_buscar:
    messagebox.showerror("Error", "Ingrese un apellido paterno para buscar.")
    return

  dato_texto_inicial = (
      f"Registros activos en memoria: {len(dato_registros)} elementos\n"
      f"Buscar Apellido Paterno: {dato_apellido_buscar}\n\n"
  )
  dato_salida_tabla = buscar_por_apellido_paterno(dato_registros, dato_apellido_buscar)

  dato_ultimo_apellido_buscado = dato_apellido_buscar
  dato_ultimo_resultado_texto = dato_texto_inicial + dato_salida_tabla

  mostrar_texto_animado(dato_ultimo_resultado_texto)


# --- CONFIGURACIÓN DE LA VENTANA PRINCIPAL ---
dato_root = tk.Tk()
dato_root.title("Busqueda Secuencial - Snoopy & Excel")
dato_root.geometry("780x880")
dato_root.config(bg="#FFF0F5")

dato_frame_header = tk.Frame(dato_root, bg="#FFE4E1", bd=2, relief="groove")
dato_frame_header.pack(pady=10, fill="x", padx=15)

dato_snoopy = SnoopyAnimado(dato_frame_header, bg="#FFE4E1")
dato_snoopy.pack(side=tk.LEFT, padx=15)

dato_frame_titulos = tk.Frame(dato_frame_header, bg="#FFE4E1")
dato_frame_titulos.pack(side=tk.LEFT, expand=True, fill="both", pady=10)

dato_lbl_titulo = tk.Label(
    dato_frame_titulos,
    text="Busqueda Secuencial Interactiva",
    font=("Segoe UI", 16, "bold"),
    bg="#FFE4E1",
    fg="#8A2BE2",
)
dato_lbl_titulo.pack(anchor="w")

dato_lbl_subtitulo = tk.Label(
    dato_frame_titulos,
    text="Importacion aleatoria desde Excel (10 registros) y reporte PDF",
    font=("Segoe UI", 9, "italic"),
    bg="#FFE4E1",
    fg="#6A5ACD",
)
dato_lbl_subtitulo.pack(anchor="w", pady=2)

dato_btn_excel = tk.Button(
    dato_frame_titulos,
    text="Adjuntar Excel (.xlsx) - 10 Aleatorios",
    command=cargar_desde_excel,
    bg="#E6E6FA",
    fg="#4B0082",
    font=("Segoe UI", 9, "bold"),
    padx=10,
    pady=4,
    relief="raised",
)
dato_btn_excel.pack(anchor="w", pady=6)

dato_frame_form = tk.LabelFrame(
    dato_root,
    text=" Muestra Activa (10 Registros) ",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=8,
)
dato_frame_form.pack(pady=4, padx=15, fill="x")

tk.Label(
    dato_frame_form, text="DNI", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=1, padx=5)
tk.Label(
    dato_frame_form, text="A. Paterno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=2, padx=5)
tk.Label(
    dato_frame_form, text="A. Materno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=3, padx=5)
tk.Label(
    dato_frame_form,
    text="Nombres",
    bg="#FFE4E1",
    font=("Segoe UI", 9, "bold"),
).grid(row=0, column=4, padx=5)

dato_entradas_dni = []
dato_entradas_paterno = []
dato_entradas_materno = []
dato_entradas_nombre = []

dato_ejemplos_iniciales = [
    ("45123456", "Churata", "Yucra", "Licia D' Aline"),
    ("78451236", "Mamani", "Roque", "Reynaldo"),
    ("12345678", "Condori", "Vilca", "Jorge Luis"),
    ("98765432", "Perez", "Gomez", "Ana Maria"),
    ("45678912", "Quispe", "Flores", "Carlos Alberto"),
]

for dato_i in range(10):
  tk.Label(
      dato_frame_form, text=f"[{dato_i}]", bg="#FFE4E1", font=("Segoe UI", 8, "bold")
  ).grid(row=dato_i + 1, column=0, sticky="w", pady=2)

  dato_e_dni = tk.Entry(dato_frame_form, width=11, font=("Segoe UI", 9))
  dato_e_dni.grid(row=dato_i + 1, column=1, padx=5, pady=2)
  dato_entradas_dni.append(dato_e_dni)

  dato_e_pat = tk.Entry(dato_frame_form, width=14, font=("Segoe UI", 9))
  dato_e_pat.grid(row=dato_i + 1, column=2, padx=5, pady=2)
  dato_entradas_paterno.append(dato_e_pat)

  dato_e_mat = tk.Entry(dato_frame_form, width=14, font=("Segoe UI", 9))
  dato_e_mat