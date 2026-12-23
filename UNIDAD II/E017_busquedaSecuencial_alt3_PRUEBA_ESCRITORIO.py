import tkinter as tk
from tkinter import messagebox


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_secuencial(dato_arreglo, dato_buscar):
  dato_resultados_texto = ""
  dato_encontrado = 0
  dato_n = len(dato_arreglo)

  # Cabecera y línea divisoria exacta
  dato_resultados_texto += f"{'iteracion':<12} {'i':<6} {'arreglo[i]'}\n"
  dato_resultados_texto += "--------------------------------------------------\n"

  for dato_i in range(dato_n):
    dato_iteracion = dato_i + 1

    if dato_arreglo[dato_i] == dato_buscar:
      dato_resultados_texto += (
          f"{dato_iteracion:<12} {dato_i:<6} {dato_arreglo[dato_i]:<12}    Si\n"
      )
      dato_resultados_texto += "\nElemento encontrado:\n"
      dato_resultados_texto += f"indice: {dato_i}\n"
      dato_resultados_texto += f"iteracion: {dato_iteracion}\n"
      dato_resultados_texto += f"contenido: {dato_arreglo[dato_i]}\n"
      dato_encontrado = 1
      break
    else:
      dato_resultados_texto += (
          f"{dato_iteracion:<12} {dato_i:<6} {dato_arreglo[dato_i]:<12}    No\n"
      )

  if dato_encontrado == 0:
    dato_resultados_texto += (
        f"\nEl numero {dato_buscar} no se encuentra en el arreglo.\n"
    )

  return dato_resultados_texto


# --- FUNCIÓN DE CONTROL DE LA INTERFAZ ---
def ejecutar():
  try:
    dato_texto_arreglo = dato_entrada_arreglo.get()
    if "," in dato_texto_arreglo:
      dato_arreglo = [int(dato_x.strip()) for dato_x in dato_texto_arreglo.split(",") if dato_x.strip()]
    else:
      dato_arreglo = [int(dato_x) for dato_x in dato_texto_arreglo.split() if dato_x.strip()]

    if not dato_arreglo:
      messagebox.showerror("Error", "El arreglo no puede estar vacio.")
      return

    dato_buscar = int(dato_entrada_buscar.get())
  except ValueError:
    messagebox.showerror(
        "Error", "Por favor, ingrese unicamente numeros enteros validos."
    )
    return

  dato_txt_resultado.config(state=tk.NORMAL)
  dato_txt_resultado.delete("1.0", tk.END)

  dato_txt_resultado.insert(tk.END, f"Arreglo ingresado: {dato_arreglo}\n")
  dato_txt_resultado.insert(tk.END, f"Buscar: {dato_buscar}\n\n")

  dato_salida_tabla = buscar_secuencial(dato_arreglo, dato_buscar)
  dato_txt_resultado.insert(tk.END, dato_salida_tabla)

  dato_txt_resultado.config(state=tk.DISABLED)


# --- CONFIGURACIÓN DE LA VENTANA (Estética Pastel Femenina) ---
dato_root = tk.Tk()
dato_root.title("Busqueda Secuencial - Prueba de Escritorio")
dato_root.geometry("580x620")
dato_root.config(bg="#FFF0F5")  # Fondo rosa pastel muy suave

# Título principal
dato_lbl_titulo = tk.Label(
    dato_root,
    text="Busqueda Secuencial",
    font=("Segoe UI", 16, "bold"),
    bg="#FFF0F5",
    fg="#8A2BE2",  # Lila elegante
)
dato_lbl_titulo.pack(pady=12)

# Contenedor de entradas
dato_frame_inputs = tk.Frame(
    dato_root, bg="#FFE4E1", padx=15, pady=15, relief="groove", bd=2
)
dato_frame_inputs.pack(pady=5, padx=20, fill="x")

dato_lbl_arreglo = tk.Label(
    dato_frame_inputs,
    text="Elementos del arreglo (ej: 64, 25, 12, 22, 11):",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
dato_lbl_arreglo.grid(row=0, column=0, sticky="w", pady=3)

dato_entrada_arreglo = tk.Entry(
    dato_frame_inputs, width=32, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
dato_entrada_arreglo.grid(row=1, column=0, pady=5, sticky="w")
dato_entrada_arreglo.insert(0, "64, 25, 12, 22, 11")

dato_lbl_buscar = tk.Label(
    dato_frame_inputs,
    text="Numero que va a buscar:",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
dato_lbl_buscar.grid(row=2, column=0, sticky="w", pady=(8, 3))

dato_entrada_buscar = tk.Entry(
    dato_frame_inputs, width=12, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
dato_entrada_buscar.grid(row=3, column=0, sticky="w", pady=5)
dato_entrada_buscar.insert(0, "22")

# Botón estilizado
dato_btn_ejecutar = tk.Button(
    dato_root,
    text="Ejecutar Busqueda",
    command=ejecutar,
    bg="#D8BFD8",  # Lila pastel
    fg="#4B0082",
    font=("Segoe UI", 11, "bold"),
    activebackground="#FFB6C1",
    relief="raised",
    padx=12,
    pady=6,
)
dato_btn_ejecutar.pack(pady=12)

# Cuadro de resultados
dato_txt_resultado = tk.Text(
    dato_root,
    height=18,
    width=65,
    font=("Consolas", 10),
    bg="#FFFFFF",
    fg="#333333",
    state=tk.DISABLED,
)
dato_txt_resultado.pack(pady=10, padx=20)

dato_root.mainloop()
