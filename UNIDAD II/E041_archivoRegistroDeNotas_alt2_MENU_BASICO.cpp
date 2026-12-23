#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>

using namespace std;

const string const_archivo = "notas.txt";

// Lee una linea completa; si se cierra la entrada, termina el programa
string leerLinea(const string &var_mensaje) {
    string var_texto;
    cout << var_mensaje;
    if (!getline(cin, var_texto)) {
        cout << endl;
        exit(0);
    }
    return var_texto;
}

// Pide un texto no vacio
string leerTexto(const string &var_mensaje) {
    string var_texto;
    do {
        var_texto = leerLinea(var_mensaje);
    } while (var_texto.empty());
    return var_texto;
}

// Pide un numero dentro de un rango
double leerNumero(const string &var_mensaje, double var_minimo, double var_maximo) {
    while (true) {
        stringstream var_ss(leerLinea(var_mensaje));
        double var_valor;
        char var_sobra;
        if (var_ss >> var_valor && !(var_ss >> var_sobra) && var_valor >= var_minimo && var_valor <= var_maximo)
            return var_valor;
        cout << "Dato no valido. Ingresa un valor entre "
             << var_minimo << " y " << var_maximo << endl;
    }
}

// Pide un numero entero dentro de un rango
int leerEntero(const string &var_mensaje, int var_minimo, int var_maximo) {
    while (true) {
        double var_valor = leerNumero(var_mensaje, var_minimo, var_maximo);
        if (var_valor == static_cast<int>(var_valor))
            return static_cast<int>(var_valor);
        cout << "Debe ser un numero entero" << endl;
    }
}

bool tieneDatos() {
    ifstream var_archivo(const_archivo);
    return var_archivo && var_archivo.peek() != ifstream::traits_type::eof();
}

void escribirCabecera(ofstream &var_archivo) {
    var_archivo << left << setw(20) << "Nombres"
            << setw(15) << "A. Paterno"
            << setw(15) << "A. Materno"
            << setw(8)  << "Edad"
            << setw(8)  << "Nota" << endl;
    var_archivo << string(66, '-') << endl;
}

void ingresarRegistros(ofstream &var_archivo) {
    int var_cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= var_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        string var_nombres  = leerTexto("Nombres: ");
        string var_a_paterno = leerTexto("A. Paterno: ");
        string var_a_materno = leerTexto("A. Materno: ");
        int var_edad        = leerEntero("Edad: ", 1, 120);
        double var_nota     = leerNumero("Nota (0 a 20): ", 0, 20);

        // substr recorta textos largos para no desalinear las columnas
        var_archivo << left << setw(20) << var_nombres.substr(0, 19)
                << setw(15) << var_a_paterno.substr(0, 14)
                << setw(15) << var_a_materno.substr(0, 14)
                << setw(8)  << var_edad
                << setw(8)  << var_nota << endl;
    }
    cout << "\nRegistros guardados en " << const_archivo << endl;
}

// Crea el archivo desde cero
void escribirArchivo() {
    if (tieneDatos()) {
        string var_r = leerLinea("Se borraran los registros anteriores. Continuar? (s/n): ");
        if (var_r != "s" && var_r != "S") {
            cout << "Operacion cancelada" << endl;
            return;
        }
    }

    ofstream var_archivo(const_archivo);
    if (!var_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    escribirCabecera(var_archivo);
    ingresarRegistros(var_archivo);
}

// Muestra el contenido del archivo
void leerArchivo() {
    ifstream var_archivo(const_archivo);
    if (!var_archivo || !tieneDatos()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }

    cout << "\n--- Contenido de " << const_archivo << " ---\n" << endl;
    string var_linea;
    while (getline(var_archivo, var_linea))
        cout << var_linea << endl;
}

// Agrega registros al final sin borrar los anteriores
void agregarRegistros() {
    bool var_existe = tieneDatos();

    ofstream var_archivo(const_archivo, ios::app);
    if (!var_archivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    if (!var_existe)
        escribirCabecera(var_archivo);
    ingresarRegistros(var_archivo);
}

int main() {
    int var_opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Salir" << endl;
        var_opcion = leerEntero("Elige una opcion: ", 1, 4);

        switch (var_opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: cout << "Hasta luego" << endl; break;
        }
    } while (var_opcion != 4);

    return 0;
}