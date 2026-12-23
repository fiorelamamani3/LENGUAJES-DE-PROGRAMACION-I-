#include <iostream>
#include <vector>

using namespace std;

int main (){
	int var_n, i, var_valor, var_indice = -1, var_iteracion = 0;
	int var_arreglo[100];
	
	cout << "Ingrese la cantidad de elementos del arreglo: ";
	cin >> var_n; 
	
	cout << "Ingreso de valores: " << endl; 
	
    for (i = 0; i < var_n; i++) {
        cout << "Elemento [" << i << "]: ";
        cin >> var_arreglo[i];
        }
	
	cout << "Arreglo : " << endl;
	cout <<  "[ "; 
	
    for (i = 0; i < var_n; i++) {
        cout << var_arreglo[i] << " ";
    }
    
	cout << "]" << endl;
	
	cout << "Que valor desea buscar? ";
    cin >> var_valor;
    

    for (i = 0; i < var_n; i++) {
        var_iteracion++;                
        if (var_arreglo[i] == var_valor) {
            var_indice = i;
            break;              
        }
    }
	
    if (var_indice != -1) {
        cout << "Valor buscado: " << var_valor << endl;
        cout << "Indice: " << var_indice << endl;
        cout << "Iteracion: " << var_iteracion << endl;
        cout << "Contenido:  arreglo[" << var_indice << "] = " << var_arreglo[var_indice] << endl;
    } else {
        cout << "El valor " << var_valor << " NO se encontro en el arreglo"<<endl;
    }

    return 0;
	
}