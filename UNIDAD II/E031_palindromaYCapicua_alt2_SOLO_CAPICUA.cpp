#include <iostream>
#include <string>

using namespace std;

int main() {
    string var_numero, var_limpia = "", var_invertida = "";
    cout << "Escriba un numero: ";
    getline(cin, var_numero);

    for (int i = 0; i < var_numero.length(); i++) {
        if (var_numero[i] != ' ') {
            var_limpia += var_numero[i];
        }
    }

    for (int i = var_limpia.length() - 1; i >= 0; i--) {
        var_invertida += var_limpia[i];
    }

    if (var_limpia == var_invertida && var_limpia != "") {
        cout << "Es capicua" << endl;
    } else {
        cout << "No es capicua" << endl;
    }

    return 0;
}