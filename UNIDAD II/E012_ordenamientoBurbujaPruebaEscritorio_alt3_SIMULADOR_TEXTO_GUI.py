import tkinter as tk
from tkinter import messagebox, scrolledtext

def mostrar_array(dato_arr):
    return "[" + ", ".join(map(str, dato_arr)) + "]"

def ejecutar_burbuja(dato_arr_original, dato_texto_salida):
    dato_arr = list(dato_arr_original)
    dato_n = len(dato_arr)
    
    dato_texto_salida.insert(tk.END, f"Números almacenados en un array = {mostrar_array(dato_arr)}\n\n")
    dato_texto_salida.insert(tk.END, "Prueba de escritorio\n\n")
    
    dato_indices_str = ", ".join([f"números [{dato_i}] = {dato_arr[dato_i]}" for dato_i in range(dato_n)])
    dato_texto_salida.insert(tk.END, f"Índices : {dato_indices_str}\n\n")
    
    for dato_i in range(dato_n - 1):
        dato_texto_salida.insert(tk.END, f"Pasada {dato_i + 1} (i = {dato_i}), j varía de 0 a {dato_n - 2 - dato_i}:\n\n")
        
        for dato_j in range(dato_n - 1 - dato_i):
            dato_texto_salida.insert(tk.END, f"  j = {dato_j}: {dato_arr[dato_j]} > {dato_arr[dato_j + 1]}? ")
            if dato_arr[dato_j] > dato_arr[dato_j + 1]:
                dato_texto_salida.insert(tk.END, "Sí. Intercambio -> ")
                dato_arr[dato_j], dato_arr[dato_j + 1] = dato_arr[dato_j + 1], dato_arr[dato_j]
                dato_texto_salida.insert(tk.END, f"{mostrar_array(dato_arr)}\n\n")
            else:
                dato_texto_salida.insert(tk.END, "No.\n\n")
                
        dato_texto_salida.insert(tk.END, f"Resultado: {mostrar_array(dato_arr)}\n\n")
        
    dato_texto_salida.insert(tk.END, f"Resultado final: {mostrar_array(dato_arr)}\n")

def iniciar_ordenamiento(dato_entry_numeros, dato_texto_salida):
    dato_texto_salida.delete(1.0, tk.END)
    dato_entrada = dato_entry_numeros.get().strip()
    if not dato_entrada:
        dato_arr = [64, 25, 12, 22, 11]
    else:
        try:
            dato_arr = [int(dato_x.strip()) for dato_x in dato_entrada.split(",")]
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa solo números enteros separados por comas.")
            return
            
    ejecutar_burbuja(dato_arr, dato_texto_salida)

def crear_interfaz():
    dato_ventana = tk.Tk()
    dato_ventana.title("Simulador de Ordenamiento Burbuja")
    dato_ventana.geometry("750x600")  # Corregido de comas a 'x'
    
    # Paleta de colores femenina y delicada (tonos pasteles, rosados y cremas)
    CONST_COLOR_FONDO = "#fdf6f9"
    CONST_COLOR_CONTENEDOR = "#ffffff"
    CONST_COLOR_BOTON = "#e8a4a4"
    CONST_COLOR_BOTON_HOVER = "#f4c2c2"
    CONST_COLOR_TEXTO = "#4a3b4c"
    
    dato_ventana.config(bg=CONST_COLOR_FONDO)
    
    # Título principal
    dato_titulo = tk.Label(dato_ventana, text="Ordenamiento Burbuja - Prueba de Escritorio", 
                      font=("Helvetica", 13, "bold"), bg=CONST_COLOR_FONDO, fg=CONST_COLOR_TEXTO)
    dato_titulo.pack(pady=15)
    
    # Contenedor de entrada
    dato_frame_input = tk.Frame(dato_ventana, bg=CONST_COLOR_FONDO)
    dato_frame_input.pack(pady=5)
    
    dato_lbl_inst = tk.Label(dato_frame_input, text="Ingresa los números separados por comas:", 
                        font=("Helvetica", 10), bg=CONST_COLOR_FONDO, fg=CONST_COLOR_TEXTO)
    dato_lbl_inst.pack(anchor="w", pady=2)
    
    dato_entry_numeros = tk.Entry(dato_frame_input, font=("Helvetica", 11), width=45, bd=2, relief="groove")
    dato_entry_numeros.insert(0, "64, 25, 12, 22, 11")
    dato_entry_numeros.pack(side=tk.LEFT, padx=5, pady=5)
    
    dato_btn_ordenar = tk.Button(dato_frame_input, text="Simular", font=("Helvetica", 10, "bold"),
                            bg=CONST_COLOR_BOTON, fg="white", activebackground=CONST_COLOR_BOTON_HOVER,
                            relief="raised", bd=2, padx=10, pady=2,
                            command=lambda: iniciar_ordenamiento(dato_entry_numeros, dato_area_texto))
    dato_btn_ordenar.pack(side=tk.LEFT, padx=5, pady=5)
    
    # Área de texto desplazable para mostrar el paso a paso
    dato_frame_texto = tk.Frame(dato_ventana, bg=CONST_COLOR_CONTENEDOR, bd=2, relief="groove")
    dato_frame_texto.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
    
    dato_area_texto = scrolledtext.ScrolledText(dato_frame_texto, wrap=tk.WORD, font=("Consolas", 10), 
                                         bg="#fffefd", fg="#3a2e3b", bd=0)
    dato_area_texto.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
    
    dato_ventana.mainloop()

if __name__ == "__main__":
    crear_interfaz()
