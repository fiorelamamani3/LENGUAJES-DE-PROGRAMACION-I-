import tkinter as tk
from tkinter import messagebox

# --- Variables globales ---
dato_primer_numero = None
dato_operacion = None
dato_esperando_segundo = False

def agregar_digito(dato_digito):
    """Agrega un dígito al display."""
    global dato_esperando_segundo
    if dato_esperando_segundo:
        dato_display_var.set("")
        dato_esperando_segundo = False
    
    dato_actual = dato_display_var.get()
    if dato_actual == "0":
        dato_display_var.set(dato_digito)
    else:
        dato_display_var.set(dato_actual + dato_digito)

def agregar_punto():
    """Agrega el punto decimal si no existe."""
    dato_actual = dato_display_var.get()
    if "." not in dato_actual:
        dato_display_var.set(dato_actual + ".")

def seleccionar_operacion(dato_op):
    """Guarda el primer número y la operación elegida."""
    global dato_primer_numero, dato_operacion, dato_esperando_segundo
    
    try:
        dato_primer_numero = float(dato_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    dato_operacion = dato_op
    dato_esperando_segundo = True
    dato_lbl_operacion.config(text=f"{dato_primer_numero} {dato_op}")

def calcular():
    """Realiza la operación y muestra el resultado."""
    global dato_primer_numero, dato_operacion, dato_esperando_segundo
    
    if dato_operacion is None or dato_primer_numero is None:
        return
    
    try:
        dato_segundo_numero = float(dato_display_var.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    try:
        if dato_operacion == "+":
            dato_resultado = dato_primer_numero + dato_segundo_numero
        elif dato_operacion == "-":
            dato_resultado = dato_primer_numero - dato_segundo_numero
        elif dato_operacion == "×":
            dato_resultado = dato_primer_numero * dato_segundo_numero
        elif dato_operacion == "÷":
            if dato_segundo_numero == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero")
                limpiar()
                return
            dato_resultado = dato_primer_numero / dato_segundo_numero
        else:
            return
    except Exception as e:
        messagebox.showerror("Error", f"Error en el cálculo: {e}")
        return
    
    # Mostrar resultado (sin .0 si es entero)
    if dato_resultado == int(dato_resultado):
        dato_display_var.set(str(int(dato_resultado)))
    else:
        dato_display_var.set(str(round(dato_resultado, 6)))
    
    dato_lbl_operacion.config(text=f"{dato_primer_numero} {dato_operacion} {dato_segundo_numero} =")
    
    # Reiniciar para la siguiente operación
    dato_primer_numero = None
    dato_operacion = None
    dato_esperando_segundo = False

def limpiar():
    """Reinicia todo."""
    global dato_primer_numero, dato_operacion, dato_esperando_segundo
    dato_display_var.set("0")
    dato_lbl_operacion.config(text="")
    dato_primer_numero = None
    dato_operacion = None
    dato_esperando_segundo = False

def borrar_ultimo():
    """Borra el último dígito."""
    dato_actual = dato_display_var.get()
    if len(dato_actual) > 1:
        dato_display_var.set(dato_actual[:-1])
    else:
        dato_display_var.set("0")

def cambiar_signo():
    """Cambia el signo del número actual."""
    dato_actual = dato_display_var.get()
    if dato_actual and dato_actual != "0":
        if dato_actual.startswith("-"):
            dato_display_var.set(dato_actual[1:])
        else:
            dato_display_var.set("-" + dato_actual)

# --- Ventana principal ---
dato_ventana = tk.Tk()
dato_ventana.title("Calculadora")
dato_ventana.geometry("340x480")
dato_ventana.resizable(False, False)
dato_ventana.configure(bg="#2c3e50")

# --- Variables ---
dato_display_var = tk.StringVar(value="0")

# --- Display ---
dato_marco_display = tk.Frame(dato_ventana, bg="#2c3e50")
dato_marco_display.pack(pady=15, padx=15, fill="x")

dato_lbl_operacion = tk.Label(dato_marco_display, text="", font=("Arial", 11), 
                          bg="#2c3e50", fg="#bdc3c7", anchor="e")
dato_lbl_operacion.pack(fill="x")

dato_lbl_display = tk.Label(dato_marco_display, textvariable=dato_display_var, 
                        font=("Arial", 28, "bold"), 
                        bg="white", fg="#2c3e50", anchor="e", 
                        padx=10, pady=10, relief="sunken", bd=2)
dato_lbl_display.pack(fill="x")

# --- Marco de botones ---
dato_marco_botones = tk.Frame(dato_ventana, bg="#2c3e50")
dato_marco_botones.pack(padx=15, pady=10, fill="both", expand=True)

# Estilos de botones
dato_estilo_numero = {"font": ("Arial", 16, "bold"), "bg": "#ecf0f1", "fg": "#2c3e50",
                 "activebackground": "#bdc3c7", "relief": "raised", "bd": 1}
dato_estilo_operacion = {"font": ("Arial", 16, "bold"), "bg": "#3498db", "fg": "white",
                    "activebackground": "#2980b9", "relief": "raised", "bd": 1}
dato_estilo_igual = {"font": ("Arial", 16, "bold"), "bg": "#27ae60", "fg": "white",
                "activebackground": "#229954", "relief": "raised", "bd": 1}
dato_estilo_limpiar = {"font": ("Arial", 16, "bold"), "bg": "#e74c3c", "fg": "white",
                  "activebackground": "#c0392b", "relief": "raised", "bd": 1}

# --- Fila 0: C, ⌫, +/-, ÷ ---
tk.Button(dato_marco_botones, text="C", command=limpiar, 
          **dato_estilo_limpiar).grid(row=0, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="⌫", command=borrar_ultimo, 
          **dato_estilo_operacion).grid(row=0, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="+/-", command=cambiar_signo, 
          **dato_estilo_operacion).grid(row=0, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="÷", command=lambda: seleccionar_operacion("÷"), 
          **dato_estilo_operacion).grid(row=0, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 1: 7, 8, 9, × ---
tk.Button(dato_marco_botones, text="7", command=lambda: agregar_digito("7"), 
          **dato_estilo_numero).grid(row=1, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="8", command=lambda: agregar_digito("8"), 
          **dato_estilo_numero).grid(row=1, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="9", command=lambda: agregar_digito("9"), 
          **dato_estilo_numero).grid(row=1, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="×", command=lambda: seleccionar_operacion("×"), 
          **dato_estilo_operacion).grid(row=1, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 2: 4, 5, 6, - ---
tk.Button(dato_marco_botones, text="4", command=lambda: agregar_digito("4"), 
          **dato_estilo_numero).grid(row=2, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="5", command=lambda: agregar_digito("5"), 
          **dato_estilo_numero).grid(row=2, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="6", command=lambda: agregar_digito("6"), 
          **dato_estilo_numero).grid(row=2, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="-", command=lambda: seleccionar_operacion("-"), 
          **dato_estilo_operacion).grid(row=2, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 3: 1, 2, 3, + ---
tk.Button(dato_marco_botones, text="1", command=lambda: agregar_digito("1"), 
          **dato_estilo_numero).grid(row=3, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="2", command=lambda: agregar_digito("2"), 
          **dato_estilo_numero).grid(row=3, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="3", command=lambda: agregar_digito("3"), 
          **dato_estilo_numero).grid(row=3, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="+", command=lambda: seleccionar_operacion("+"), 
          **dato_estilo_operacion).grid(row=3, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 4: 0, ., = ---
tk.Button(dato_marco_botones, text="0", command=lambda: agregar_digito("0"), 
          **dato_estilo_numero).grid(row=4, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text=".", command=agregar_punto, 
          **dato_estilo_numero).grid(row=4, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(dato_marco_botones, text="=", command=calcular, 
          **dato_estilo_igual).grid(row=4, column=2, columnspan=2, sticky="nsew", padx=3, pady=3)

# --- Configurar grid para que se expanda ---
for dato_i in range(4):
    dato_marco_botones.columnconfigure(dato_i, weight=1)
for dato_i in range(5):
    dato_marco_botones.rowconfigure(dato_i, weight=1)

# --- Iniciar aplicación ---
dato_ventana.mainloop()
