#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char var_nombre[30];
    char var_apellido[30];
    char var_completo[60];

    cout << "Nombre: ";
    cin.getline(var_nombre, 30); // lee hasta 29 caracteres + '\0'
    cout << "Apellido: ";
    cin.getline(var_apellido, 30);

    cout << "Tu nombre tiene " << strlen(var_nombre) << " letras" << endl;

    strcpy(var_completo, var_nombre);      // completo = nombre
    strcat(var_completo, " ");          // completo = completo + " "
    strcat(var_completo, var_apellido);     // completo = completo + apellido
    cout << "Nombre completo: " << var_completo << endl;

    if (strcmp(var_nombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
