// Programa: Datos Personales
// Funcion : Solicita nombre, apellido y edad al usuario y los muestra formateados en pantalla (nombre completo y edad).
#include <iostream>
#include <string>
using namespace std;

int main() {
    string var_nombre, var_apellido;
    int var_edad;

    cout << "Ingresa tu nombre: ";
    cin >> var_nombre;
    cout << "Ingresa tu apellido: ";
    cin >> var_apellido;
    cout << "Ingresa tu edad: ";
    cin >> var_edad;

    cout << "Nombre completo: " << var_nombre << " " << var_apellido << endl;
    cout << "Edad: " << var_edad << " anios" << endl;

    return 0;
}
