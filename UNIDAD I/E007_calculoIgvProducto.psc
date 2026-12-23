Algoritmo CalcularElIgvDeUnProducto
    Definir var_precio, var_igv, var_preciofinal Como Real
    
    Escribir "Ingrese el precio del producto:"
    Leer  var_precio
	
	var_igv <- var_precio * (18 / 100)
	var_preciofinal <- var_precio + var_igv
    
    Escribir "El precio del producto es:", var_precio
    Escribir "El IGV del producto es: ", var_igv
	Escribir "El precio final del producto es: ", var_preciofinal
FinAlgoritmo
