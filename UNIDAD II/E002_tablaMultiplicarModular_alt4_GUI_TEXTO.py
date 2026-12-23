import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    """Genera la tabla de multiplicar del número ingresado."""
    try:
        dato_n = int(dato_entry_n.get())
        dato_txt_resultado.config(state=tk.NORMAL)
        dato_txt_resultado.delete("1.0", tk.END)
        
        dato_txt_resultado.insert(tk.END, f"--- Tabla del {dato_n} ---\n")
        for dato_i in range(1, 11):
            dato_txt_resultado.insert(tk.END, f"{dato_n} x {dato_i} = {dato_n * dato_i}\n")
            
        dato_txt_resultado.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido ")

dato_ventana = tk.Tk()
dato_ventana.title("Tabla de Multiplicar ")
dato_ventana.geometry("325x420")
dato_ventana.configure(bg="#FFF0F5")  
dato_ventana.resizable(False, False)

dato_lbl_titulo = tk.Label(
    dato_ventana, text=" Tablas Mágicas ", 
    font=("Comic Sans MS", 16, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
dato_lbl_titulo.pack(pady=12)

dato_frame_input = tk.Frame(dato_ventana, bg="#FFF0F5")
dato_frame_input.pack(pady=5)

dato_lbl_num = tk.Label(
    dato_frame_input, text="Número:", 
    font=("Segoe UI", 11, "bold"), 
    bg="#FFF0F5", fg="#6B4226"
)
dato_lbl_num.pack(side="left", padx=5)

dato_entry_n = tk.Entry(
    dato_frame_input, font=("Segoe UI", 12), 
    width=8, justify="center", bd=0, 
    relief="flat", highlightbackground="#D8BFD8", highlightthickness=2
)
dato_entry_n.pack(side="left", padx=5)
dato_entry_n.focus_set()

dato_btn_calcular = tk.Button(
    dato_ventana, text="Calcular ", 
    font=("Segoe UI", 11, "bold"), 
    bg="#D8BFD8", fg="white", 
    activebackground="#DA70D6", 
    bd=0, relief="flat", padx=10, pady=3,
    command=calcular_tabla
)
dato_btn_calcular.pack(pady=10)

dato_txt_resultado = tk.Text(
    dato_ventana, font=("Segoe UI", 11), 
    width=26, height=12, 
    bg="#FFF8F8", fg="#6B4226", 
    bd=0, relief="flat",
    state=tk.DISABLED
)
dato_txt_resultado.pack(pady=5)

dato_ventana.mainloop()
