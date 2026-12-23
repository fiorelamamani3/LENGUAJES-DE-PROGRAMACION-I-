#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <vector>

using namespace std;

const string const_archivo = "notas.txt";
const double const_nota_aprobatoria = 10.5;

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

// Pide los datos de un alumno y devuelve la fila con formato
string pedirRegistro() {
    string var_nombres  = leerTexto("Nombres: ");
    string var_a_paterno = leerTexto("A. Paterno: ");
    string var_a_materno = leerTexto("A. Materno: ");
    int var_edad        = leerEntero("Edad: ", 1, 120);
    double var_nota     = leerNumero("Nota (0 a 20): ", 0, 20);

    // substr recorta textos largos para no desalinear las columnas
    stringstream var_fila;
    var_fila << left << setw(20) << var_nombres.substr(0, 19)
         << setw(15) << var_a_paterno.substr(0, 14)
         << setw(15) << var_a_materno.substr(0, 14)
         << setw(8)  << var_edad
         << setw(8)  << var_nota;
    return var_fila.str();
}

void ingresarRegistros(ofstream &var_archivo) {
    int var_cantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= var_cantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        var_archivo << pedirRegistro() << endl;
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

// Carga solo los registros (salta las 2 lineas de cabecera)
vector<string> cargarRegistros() {
    vector<string> var_registros;
    ifstream var_archivo(const_archivo);
    string var_linea;
    int var_numero = 0;
    while (getline(var_archivo, var_linea))
        if (++var_numero > 2 && !var_linea.empty())
            var_registros.push_back(var_linea);
    return var_registros;
}

// Reescribe el archivo usando uno temporal, para no perder datos si falla
bool guardarRegistros(const vector<string> &var_registros) {
    const string const_temporal = "notas.tmp";
    ofstream var_archivo(const_temporal);
    if (!var_archivo)
        return false;
    escribirCabecera(var_archivo);
    for (size_t i = 0; i < var_registros.size(); i++)
        var_archivo << var_registros[i] << endl;
    var_archivo.close();
    if (!var_archivo)
        return false;
    remove(const_archivo.c_str());
    return rename(const_temporal.c_str(), const_archivo.c_str()) == 0;
}

// Muestra los registros numerados y devuelve la posicion elegida (-1 = cancelar)
int elegirRegistro(const vector<string> &var_registros) {
    if (var_registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return -1;
    }
    cout << endl;
    for (size_t i = 0; i < var_registros.size(); i++)
        cout << setw(4) << right << i + 1 << ". " << var_registros[i] << endl;
    return leerEntero("Numero de registro (0 para cancelar): ",
                      0, static_cast<int>(var_registros.size())) - 1;
}

void borrarRegistro() {
    vector<string> var_registros = cargarRegistros();
    int var_pos = elegirRegistro(var_registros);
    if (var_pos < 0)
        return;

    cout << var_registros[var_pos] << endl;
    string var_r = leerLinea("Borrar este registro? (s/n): ");
    if (var_r != "s" && var_r != "S") {
        cout << "Operacion cancelada" << endl;
        return;
    }
    var_registros.erase(var_registros.begin() + var_pos);
    cout << (guardarRegistros(var_registros) ? "Registro borrado"
                                         : "No se pudo guardar el archivo") << endl;
}

void modificarRegistro() {
    vector<string> var_registros = cargarRegistros();
    int var_pos = elegirRegistro(var_registros);
    if (var_pos < 0)
        return;

    cout << "\nIngresa los nuevos datos" << endl;
    var_registros[var_pos] = pedirRegistro();
    cout << (guardarRegistros(var_registros) ? "Registro modificado"
                                         : "No se pudo guardar el archivo") << endl;
}

string aMinusculas(string var_texto) {
    for (size_t i = 0; i < var_texto.size(); i++)
        var_texto[i] = tolower(static_cast<unsigned char>(var_texto[i]));
    return var_texto;
}

// Busca por nombre o apellido, sin distinguir mayusculas
void buscarRegistro() {
    vector<string> var_registros = cargarRegistros();
    if (var_registros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    string var_buscado = aMinusculas(leerTexto("Nombre o apellido a buscar: "));
    int var_encontrados = 0;
    for (size_t i = 0; i < var_registros.size(); i++) {
        // los primeros 50 caracteres son nombres y apellidos
        if (aMinusculas(var_registros[i].substr(0, 50)).find(var_buscado) != string::npos) {
            cout << var_registros[i] << endl;
            var_encontrados++;
        }
    }
    cout << "Coincidencias: " << var_encontrados << endl;
}

// Promedio, nota mayor, nota menor y aprobados
void mostrarEstadisticas() {
    vector<string> var_registros = cargarRegistros();
    double var_suma = 0, var_mayor = 0, var_menor = 20;
    int var_total = 0, var_aprobados = 0;

    for (size_t i = 0; i < var_registros.size(); i++) {
        if (var_registros[i].size() <= 58)
            continue;
        double var_nota = atof(var_registros[i].substr(58).c_str());
        var_suma += var_nota;
        if (var_nota > var_mayor) var_mayor = var_nota;
        if (var_nota < var_menor) var_menor = var_nota;
        if (var_nota >= const_nota_aprobatoria) var_aprobados++;
        var_total++;
    }
    if (var_total == 0) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    cout << "\nAlumnos:      " << var_total
         << "\nPromedio:     " << var_suma / var_total
         << "\nNota mayor:   " << var_mayor
         << "\nNota menor:   " << var_menor
         << "\nAprobados:    " << var_aprobados
         << "\nDesaprobados: " << var_total - var_aprobados << endl;
}

int main() {
    int var_opcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Borrar registro" << endl;
        cout << "5. Modificar registro" << endl;
        cout << "6. Buscar registro" << endl;
        cout << "7. Estadisticas" << endl;
        cout << "8. Salir" << endl;
        var_opcion = leerEntero("Elige una opcion: ", 1, 8);

        switch (var_opcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: borrarRegistro();      break;
            case 5: modificarRegistro();   break;
            case 6: buscarRegistro();      break;
            case 7: mostrarEstadisticas(); break;
            case 8: cout << "Hasta luego" << endl; break;
        }
    } while (var_opcion != 8);

    return 0;
}