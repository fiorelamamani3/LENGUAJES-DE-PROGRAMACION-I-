#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include <algorithm>

using namespace std;

bool esPalindromoTexto(const string& var_texto) {
    string var_limpio;

    for (unsigned char var_c : var_texto) {
        if (isalnum(var_c)) {
            var_limpio += static_cast<char>(tolower(var_c));
        }
    }

    string var_invertido = var_limpio;
    reverse(var_invertido.begin(), var_invertido.end());

    return !var_limpio.empty() && var_limpio == var_invertido;
}

bool esNumeroCapicua(const string& var_digitos) {
    if (var_digitos.empty()) return false;
    string var_inv = var_digitos;
    reverse(var_inv.begin(), var_inv.end());
    return var_digitos == var_inv;
}

vector<string> obtenerCapicuas(const string& var_texto) {
    vector<string> var_capicuas;
    string var_actual;

    for (unsigned char var_c : var_texto) {
        if (isdigit(var_c)) {
            var_actual += static_cast<char>(var_c);
        } else {
            if (!var_actual.empty()) {
                if (esNumeroCapicua(var_actual)) {
                    var_capicuas.push_back(var_actual);
                }
                var_actual.clear();
            }
        }
    }

    // Revisar si el texto terminó con un número
    if (!var_actual.empty() && esNumeroCapicua(var_actual)) {
        var_capicuas.push_back(var_actual);
    }

    return var_capicuas;
}

int main() {
    string var_texto;
    cout << "Escriba un texto (puede incluir palabras y numeros): ";
    getline(cin, var_texto);

    if (esPalindromoTexto(var_texto)) {
        cout << "El texto completo ES un palindromo.\n";
    } else {
        cout << "El texto completo NO es un palindromo.\n";
    }

    vector<string> var_capicuas = obtenerCapicuas(var_texto);
    if (!var_capicuas.empty()) {
        cout << "Numeros capicua encontrados: ";
        for (size_t i = 0; i < var_capicuas.size(); ++i) {
            cout << var_capicuas[i] << (i + 1 < var_capicuas.size() ? ", " : "\n");
        }
    } else {
        cout << "No se encontraron numeros capicua.\n";
    }

    return 0;
}