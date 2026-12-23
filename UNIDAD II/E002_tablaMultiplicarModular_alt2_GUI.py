import tkinter as tk
from tkinter import messagebox

def mostrar_tabla():
    # Obtener el número ingresado
    dato_entrada = dato_campo_numero.get().strip()
    
    # Validar que sea un entero
    try:
        dato_n = int(dato_entrada)
    except ValueError:
        messagebox.showerror("Error", "Debes ingresar un número entero válido.")
        return
    
    # Limpiar el área de resultados
    dato_texto_resultado.config(state="normal")
    dato_texto_resultado.delete("1.0", tk.END)
    
    # Generar la tabla
    dato_texto_resultado.insert(tk.END, f"Tabla de multiplicar del {dato_n}:\n")
    dato_texto_resultado.insert(tk.END, "-" * 25 + "\n")
    for dato_i in range(1, 11):
        dato_texto_resultado.insert(tk.END, f"{dato_n} x {dato_i:2} = {dato_n * dato_i}\n")
    
    dato_texto_resultado.config(state="disabled")

def limpiar():
    dato_campo_numero.delete(0, tk.END)
    dato_texto_resultado.config(state="normal")
    dato_texto_resultado.delete("1.0", tk.END)
    dato_texto_resultado.config(state="disabled")
    dato_campo_numero.focus()

# --- Ventana principal ---
dato_ventana = tk.Tk()
dato_ventana.title("Tabla de Multiplicar")
dato_ventana.geometry("400x450")
dato_ventana.resizable(False, False)

# --- Título ---
dato_titulo = tk.Label(dato_ventana, text="Tabla de Multiplicar", 
                  font=("Arial", 16, "bold"))
dato_titulo.pack(pady=10)

# --- Marco para entrada ---
dato_marco_entrada = tk.Frame(dato_ventana)
dato_marco_entrada.pack(pady=5)

tk.Label(dato_marco_entrada, text="Número entero:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)

dato_campo_numero = tk.Entry(dato_marco_entrada, font=("Arial", 12), width=10, justify="center")
dato_campo_numero.pack(side=tk.LEFT, padx=5)
dato_campo_numero.focus()

# Permitir presionar Enter para calcular
dato_campo_numero.bind("<Return>", lambda dato_event: mostrar_tabla())

# --- Botones ---
dato_marco_botones = tk.Frame(dato_ventana)
dato_marco_botones.pack(pady=10)

dato_btn_calcular = tk.Button(dato_marco_botones, text="Mostrar tabla", 
                         command=mostrar_tabla, 
                         font=("Arial", 11), bg="#4CAF50", fg="white", width=14)
dato_btn_calcular.pack(side=tk.LEFT, padx=5)

dato_btn_limpiar = tk.Button(dato_marco_botones, text="Limpiar", 
                        command=limpiar,
                        font=("Arial", 11), bg="#f44336", fg="white", width=10)
dato_btn_limpiar.pack(side=tk.LEFT, padx=5)

# --- Área de resultados ---
dato_texto_resultado = tk.Text(dato_ventana, font=("Courier", 11), width=32, height=13, 
                          state="disabled", bg="#f5f5f5")
dato_texto_resultado.pack(pady=10, padx=20)

# --- Iniciar ---
dato_ventana.mainloop()
