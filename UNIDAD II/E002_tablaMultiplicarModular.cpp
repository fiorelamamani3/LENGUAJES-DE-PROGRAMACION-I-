#include <iostream>
using namespace std;

//variable global 
int var_n; 

//prototipo de la funcion 
void mostrarTabla(int);

int main(){
    cout << "Ingrese un numero (1 al 9) ";
    cin >> var_n; 
    cout << "\nTabla de multiplicar del : " << var_n << "\n";
    mostrarTabla(var_n);
    return 0;
}

//funcion que muestra la tabla de multiplicar 
void mostrarTabla(int var_n){
    int i; // Variable Local 
    for (i = 1; i <= 10; i++)   
    {
        cout << var_n << " * " << i << " = " << var_n*i << endl;
    }
}