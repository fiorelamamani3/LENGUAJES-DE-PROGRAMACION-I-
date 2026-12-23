#include <iostream>

using namespace std;

int main()
{
    int i = 1, var_n_tabla;
    char var_respuesta;
    
    cout << "Tablas de multiplicar "<<endl;
    cout << "De que numero desea la tabla de multiplicar "<<endl;
    cin >> var_n_tabla;
    do {
         cout << "Tabla del " << var_n_tabla << endl;
        
        for (int i = 1; i <= 10; i++) {
            cout << var_n_tabla << " x " << i << " = " << (var_n_tabla * i) << endl;
        }
        
        cout << "Desea imprimir el siguiente numero? (s/n): "<<endl;
        cin >> var_respuesta;
        
        	var_n_tabla += 1;
		
		} while (var_respuesta == 'S' || var_respuesta == 's');
		
		return 0;
		
}