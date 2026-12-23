// [CORREGIDO] 'P LO' debia ser 'PAR' (no compilaba)
// Programa: Clasificacion de Numeros Enteros
// Funcion : Solicita 10 numeros enteros, calcula su suma y cuenta cuantos son pares, impares y nulos usando un bucle for con acumulador y contadores multiples.
#include <iostream>
using namespace std;

int main() {
    double var_suma = 0;
    int const_nulo=0, const_par=0, const_impar=0, var_n=0;

    cout << "NUMEROS PARES E IMPARES" << endl;
    
    for (int i = 1; i <= 10; i++) {
    	cout << "Ingrese el numero " << i << ": "<<endl;
    	cin >> var_n;
        var_suma = var_suma + var_n;
        
        if (var_n == 0) {
            const_nulo += 1;
        }
        
        if (var_n%2 == 0) {
            const_par += 1;
        }
        
        if (var_n%2 == 1) {
            const_impar += 1;
        }
    }
    

    cout << "Suma total de numeros : " << var_suma << endl;         
	cout << "Total de numeros pares : " << const_par << endl;
	cout << "Total de numeros impares : " << const_impar << endl;
	cout << "Total de numeros nulos : " << const_nulo << endl;

    return 0;
}