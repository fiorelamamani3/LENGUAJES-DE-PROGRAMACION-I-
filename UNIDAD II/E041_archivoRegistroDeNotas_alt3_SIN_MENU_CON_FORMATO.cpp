#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    int var_cantidad;
    cout << "Cuantos registros deseas guardar?: ";
    cin >> var_cantidad;
    cin.ignore();

    ofstream var_archivo("notas.txt");
    if (!var_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string var_nombres, var_a_paterno, var_a_materno;
    int var_edad;
    double var_nota;

    // Escribimos la cabecera alineada en notas.txt
    var_archivo << left << setw(15) << "Nombres"
            << left << setw(15) << "A. paterno"
            << left << setw(15) << "A. Materno"
            << left << setw(8)  << "Edad"
            << left << setw(8)  << "Nota" << endl;
    var_archivo << "-------------------------------------------------------------" << endl;

    for (int i = 1; i <= var_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        cout << "Nombres: ";
        getline(cin, var_nombres);
        cout << "A. paterno: ";
        getline(cin, var_a_paterno);
        cout << "A. Materno: ";
        getline(cin, var_a_materno);
        cout << "Edad: ";
        cin >> var_edad;
        cout << "Nota: ";
        cin >> var_nota;
        cin.ignore();

        var_archivo << left << setw(15) << var_nombres
                << left << setw(15) << var_a_paterno
                << left << setw(15) << var_a_materno
                << left << setw(8)  << var_edad
                << left << setw(8)  << var_nota << endl;
    }

    var_archivo.close();

    // Leer e imprimir en consola tal como quedo guardado en notas.txt
    ifstream var_lectura("notas.txt");
    if (!var_lectura) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string var_linea;
    cout << "\n--- Contenido guardado en notas.txt ---\n" << endl;
    while (getline(var_lectura, var_linea)) {
        cout << var_linea << endl;
    }

    var_lectura.close();
    return 0;
}