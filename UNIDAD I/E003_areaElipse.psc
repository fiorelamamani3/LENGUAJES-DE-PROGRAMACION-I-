Proceso CalcularAreaElipse
    Definir var_semiejea, var_semiejeb, var_area Como Real
    
    Escribir "Ingrese el valor del semieje mayor (a): "
    Leer var_semiejea
    
    Escribir "Ingrese el valor del semieje menor (b): "
    Leer var_semiejeb
	
    var_area <- PI * var_semiejea * var_semiejeb
    
    Escribir "El área de la elipse es: ", var_area
FinProceso