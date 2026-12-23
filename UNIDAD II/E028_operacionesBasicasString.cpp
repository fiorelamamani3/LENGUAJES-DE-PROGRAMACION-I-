#include <iostream>
#include <string>

using namespace std;

int main() {
    cout << "OPERACIONES BASICAS" << endl;
    string var_correo = "liciachurata@unap.edu.pe";
    cout << "Longitud: " << var_correo.length() << endl;
    cout << "Primer caracter: " << var_correo[0] << endl;
    cout << "Ultimo caracter: " << var_correo[var_correo.length() - 1] << endl;

    size_t var_pos = var_correo.find('@');
    if (var_pos != string::npos) {
        string var_usuario = var_correo.substr(0, var_pos);
        string var_dominio = var_correo.substr(var_pos + 1);
        cout << "Usuario: " << var_usuario << endl;
        cout << "Dominio: " << var_dominio << endl;
    }

    string var_saludo = "Hola";
    var_saludo = var_saludo + ", " + "mundo";
    var_saludo += "!";
    cout << var_saludo << endl;
    
    string var_frase = "Me gusta Python";
    var_frase.replace(var_frase.find("Python"),6, "C++");
    cout << var_frase << endl;
    
    var_frase.insert(9, "mucho ");
    cout << var_frase << endl;
    
    var_frase.erase(9,6);
    cout << var_frase << endl;

    return 0;
}