// Programa: Promedio de Notas con bucle for
// Funcion : Solicita la cantidad de notas a promediar, lee cada nota con un bucle for y calcula el promedio dividiendo la suma entre el numero de notas.
#include <iostream>
using namespace std;

int main() {
    int var_suma = 0,var_nota=0,var_n;

    cout << "PROMEDIO DE NOTAS" << endl;
    cout << "Leer n notas" << endl;
    cin >> var_n;

    for (int i = 1; i <= var_n; i++) {
    	cout << "Ingrese la nota " << i << ": "<<endl;
    	cin >> var_nota;
        var_suma = var_suma + var_nota;
    }

    cout << "La suma de notas es: " << var_suma << endl;
	cout << "El promedio de notas es: " << var_suma/var_n << endl;

    return 0;
}