#include <iostream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    string var_nombre;
    int var_edad;

    cout << "Ingresa tu edad : ";
    cin >> var_edad;

    cout << "Ingresa tu nombre completo : ";
    getline(cin >> ws, var_nombre);

    cout << "Hola " << var_nombre << " tienes " << var_edad << " años" << endl;

    return 0;
}