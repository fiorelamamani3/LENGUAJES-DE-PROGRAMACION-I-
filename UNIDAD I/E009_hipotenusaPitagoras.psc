Algoritmo PitagorasNormal
    Definir var_ca, var_co, var_hipotenusa Como Real
    
    Escribir "Ingrese el Cateto Adyacente (CA):"
    Leer var_ca
    
    Escribir "Ingrese el Cateto Opuesto (CO):"
    Leer var_co
    
    var_hipotenusa <- raiz(var_ca * var_ca + var_co * var_co)
    
    Escribir "La hipotenusa es: ", var_hipotenusa
FinAlgoritmo