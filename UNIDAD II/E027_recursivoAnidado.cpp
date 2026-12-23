#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

int S(int var_n) {
    if (var_n < 10) {
        return var_n;
    }
    return S(S(var_n / 10) + (var_n % 10));
}

int trazaS(int var_n, int &var_paso, const string &var_origen_suma = "") {
    int var_paso_actual = ++var_paso;

    string var_llamada = "S(" + to_string(var_n) + ")";
    if (!var_origen_suma.empty()) {
        var_llamada += " <- " + var_origen_suma;
    }

    if (var_n < 10) {
        string var_que_hace = "Devuelve " + to_string(var_n);
        cout << left
             << setw(6) << var_paso_actual
             << setw(20) << var_llamada
             << setw(10) << "Si"
             << setw(8) << "-"
             << setw(8) << "-"
             << setw(52) << var_que_hace
             << var_n << "\n";
        return var_n;
    }

    int var_cociente = var_n / 10;
    int var_residuo = var_n % 10;

    ostringstream var_desc;
    var_desc << "S(S(" << var_cociente << ") + " << var_residuo
         << ") -> primero se resuelve lo de adentro: S(" << var_cociente << ")";

    cout << left
         << setw(6) << var_paso_actual
         << setw(20) << var_llamada
         << setw(10) << "No"
         << setw(8) << var_cociente
         << setw(8) << var_residuo
         << setw(52) << var_desc.str()
         << "Esperar\n";

    int var_val_interno = trazaS(var_cociente, var_paso, "");

    int var_suma = var_val_interno + var_residuo;
    string var_etiqueta = to_string(var_val_interno) + " + " + to_string(var_residuo);
    return trazaS(var_suma, var_paso, var_etiqueta);
}

int main() {
    int var_n;
    cout << "Ingresa un numero entero positivo: ";
    if (!(cin >> var_n) || var_n < 0) {
        cout << "Entrada invalida.\n";
        return 1;
    }

    cout << "\nPRUEBA DE ESCRITORIO\n";
    cout << left
         << setw(6) << "Paso"
         << setw(20) << "Llamada"
         << setw(10) << "n < 10?"
         << setw(8) << "n / 10"
         << setw(8) << "n % 10"
         << setw(52) << "Que hace?"
         << "Resultado\n";

    int var_paso = 0;
    int var_resultado = trazaS(var_n, var_paso);

    cout << "Resultado final de S(" << var_n << ") = " << var_resultado << " (Pasos: " << var_paso << ")\n";

    return 0;
}