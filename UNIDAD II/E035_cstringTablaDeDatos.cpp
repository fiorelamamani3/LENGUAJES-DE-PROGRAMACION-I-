#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char var_nombre[30];
    char var_apellido_paterno[30];
    char var_apellido_materno[30];
    double var_nota;
    int var_edad;

    cout << "Nombre: ";
    cin.getline(var_nombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(var_apellido_paterno, 30);

    cout << "Apellido materno: ";
    cin.getline(var_apellido_materno, 30);

    cout << "Nota: ";
    cin >> var_nota;

 	cout << "Edad: ";
    cin >> var_edad;
    
    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\t\tEdad\n";
    cout << var_nombre << "\t" << var_apellido_paterno << "\t" << var_apellido_materno << "\t" << var_nota << "\t\t" << var_edad << "\n";

    return 0;
}