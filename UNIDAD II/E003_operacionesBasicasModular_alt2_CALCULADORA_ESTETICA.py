import tkinter as tk
from tkinter import messagebox

def agregar_numero(dato_num):
    """Agrega un dígito al campo de texto enfocado actualmente."""
    dato_campo_actual = dato_ventana.focus_get()
    if dato_campo_actual in (dato_entry1, dato_entry2):
        dato_campo_actual.insert(tk.END, str(dato_num))

def borrar_campo():
    """Limpia el campo de texto activo o ambos si ninguno está seleccionado."""
    dato_campo_actual = dato_ventana.focus_get()
    if dato_campo_actual in (dato_entry1, dato_entry2):
        dato_campo_actual.delete(0, tk.END)
    else:
        dato_entry1.delete(0, tk.END)
        dato_entry2.delete(0, tk.END)

def calcular(dato_operacion):
    """Realiza el cálculo indicado."""
    try:
        dato_val1 = float(dato_entry1.get())
        dato_val2 = float(dato_entry2.get())

        if dato_operacion == '+':
            dato_res = dato_val1 + dato_val2
        elif dato_operacion == '-':
            dato_res = dato_val1 - dato_val2
        elif dato_operacion == '*':
            dato_res = dato_val1 * dato_val2
        elif dato_operacion == '/':
            if dato_val2 == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero ")
                return
            dato_res = dato_val1 / dato_val2

        if dato_res.is_integer():
            dato_lbl_resultado.config(text=f"Resultado: {int(dato_res)}")
        else:
            dato_lbl_resultado.config(text=f"Resultado: {dato_res:.2f}")

    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa números en ambos campos ")

dato_ventana = tk.Tk()
dato_ventana.title("Calculadora Estética ")
dato_ventana.geometry("360x520")
dato_ventana.configure(bg="#FFF0F5")
dato_ventana.resizable(False, False)

CONST_COLOR_BOTON_NUM = "#FFE4E1"  
CONST_COLOR_BOTON_OP = "#FADADD" 
CONST_COLOR_TEXTO = "#6B4226"   
CONST_COLOR_ACCENTO = "#D8BFD8"    

dato_lbl_titulo = tk.Label(
    dato_ventana, text=" Calculadora ", 
    font=("Comic Sans MS", 18, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
dato_lbl_titulo.pack(pady=10)

dato_frame_entradas = tk.Frame(dato_ventana, bg="#FFF0F5")
dato_frame_entradas.pack(pady=5)

tk.Label(dato_frame_entradas, text="Número 1:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=0, column=0, padx=5, pady=5)
dato_entry1 = tk.Entry(dato_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
dato_entry1.grid(row=0, column=1, padx=5, pady=5)
dato_entry1.focus_set()  

tk.Label(dato_frame_entradas, text="Número 2:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=1, column=0, padx=5, pady=5)
dato_entry2 = tk.Entry(dato_frame_entradas, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
dato_entry2.grid(row=1, column=1, padx=5, pady=5)

dato_lbl_resultado = tk.Label(
    dato_ventana, text="Resultado: -", 
    font=("Segoe UI", 14, "bold"), 
    bg="#FFF0F5", fg="#8B008B"
)
dato_lbl_resultado.pack(pady=15)

# Teclado Numérico
dato_frame_teclado = tk.Frame(dato_ventana, bg="#FFF0F5")
dato_frame_teclado.pack()

dato_botones = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1)
]

for (dato_texto, dato_fila, dato_col) in dato_botones:
    dato_btn = tk.Button(
        dato_frame_teclado, text=dato_texto, font=("Segoe UI", 12, "bold"),
        width=5, height=1, bg=CONST_COLOR_BOTON_NUM, fg=CONST_COLOR_TEXTO,
        activebackground="#FFC0CB", bd=0, relief="flat",
        command=lambda dato_t=dato_texto: agregar_numero(dato_t)
    )
    dato_btn.grid(row=dato_fila, column=dato_col, padx=4, pady=4)

dato_btn_borrar = tk.Button(
    dato_frame_teclado, text="C ", font=("Segoe UI", 11, "bold"),
    width=5, height=1, bg="#FFB6C1", fg="white",
    activebackground="#FF69B4", bd=0, relief="flat",
    command=borrar_campo
)
dato_btn_borrar.grid(row=3, column=0, padx=4, pady=4)

dato_btn_punto = tk.Button(
    dato_frame_teclado, text=".", font=("Segoe UI", 12, "bold"),
    width=5, height=1, bg=CONST_COLOR_BOTON_NUM, fg=CONST_COLOR_TEXTO,
    activebackground="#FFC0CB", bd=0, relief="flat",
    command=lambda: agregar_numero('.')
)
dato_btn_punto.grid(row=3, column=2, padx=4, pady=4)

dato_frame_operaciones = tk.Frame(dato_ventana, bg="#FFF0F5")
dato_frame_operaciones.pack(pady=15)

dato_ops = [('＋', '+'), ('－', '-'), ('×', '*'), ('÷', '/')]
for dato_text_sym, dato_symbol in dato_ops:
    dato_btn_op = tk.Button(
        dato_frame_operaciones, text=dato_text_sym, font=("Segoe UI", 14, "bold"),
        width=4, height=1, bg=CONST_COLOR_ACCENTO, fg="white",
        activebackground="#DA70D6", bd=0, relief="flat",
        command=lambda dato_s=dato_symbol: calcular(dato_s)
    )
    dato_btn_op.pack(side="left", padx=5)

dato_ventana.mainloop()
