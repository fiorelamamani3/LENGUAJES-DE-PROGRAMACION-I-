Algoritmo AreaYPerimetroRectangulo
    Definir var_base, var_altura, var_area, var_perimetro Como Real
    
    Escribir "Ingrese la base del rectángulo:"
    Leer var_base
    
    Escribir "Ingrese la altura del rectángulo:"
    Leer var_altura
    
    var_area <- var_base * var_altura
    var_perimetro <- 2 * (var_base + var_altura)
    
    Escribir "El área del rectángulo es: ", var_area
    Escribir "El perímetro del rectángulo es: ", var_perimetro
FinAlgoritmo