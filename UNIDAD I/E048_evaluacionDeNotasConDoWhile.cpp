// [CORREGIDO] linea 'nota <=5 10.4' invalida y cadena if/else mal encadenada (no compilaba)
#include <iostream>
using namespace std;

int main()
{
    double var_nota,var_n,i=0;
    
    cout<<"Ingrese la cantidad de notas"<<endl;
    cin >> var_n;
    
    do {
        cout << "Ingrese la nota del Examen Parcial (0 a 20) "<<i<<" : "<<endl;
        cin >> var_nota;

        if (var_nota < 0 || var_nota > 20) {
            cout <<endl<< "La nota ingresada no es correcta " << endl;
        }
        else if (var_nota >= 10.5 && var_nota <= 20) {
        cout << "Estado: Aprobado" << endl;
    	} 
    	else if (var_nota >= 0 && var_nota <= 10.4) {
        cout << "Estado: Desprobado" << endl;
    	}
		else {
        cout << "nota no valida" << endl;
   		}
   		 i = i + 1;
    } while (i<=var_n);


    return 0;
}
