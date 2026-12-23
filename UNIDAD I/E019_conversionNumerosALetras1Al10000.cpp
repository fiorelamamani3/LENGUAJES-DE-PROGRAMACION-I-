// Programa: Conversion de Numeros a Letras (version modular, 1 a 10000)
// Funcion : Convierte numeros del 1 al 10000 a palabras en espanol usando funciones modulares (unidades, decenas, centenas, miles) con switch, y muestra el resultado con un bucle for.
#include <iostream>
#include <string>
using namespace std;

string unidades(int var_n) {
    switch (var_n) {
        case 1: return "uno";
        case 2: return "dos";
        case 3: return "tres";
        case 4: return "cuatro";
        case 5: return "cinco";
        case 6: return "seis";
        case 7: return "siete";
        case 8: return "ocho";
        case 9: return "nueve";
        default: return "";
    }
}

string decenas(int var_n) {
    if (var_n < 10) return unidades(var_n);
    else if (var_n >= 10 && var_n < 20) {
        switch (var_n) {
            case 10: return "diez";
            case 11: return "once";
            case 12: return "doce";
            case 13: return "trece";
            case 14: return "catorce";
            case 15: return "quince";
            case 16: return "dieciseis";
            case 17: return "diecisiete";
            case 18: return "dieciocho";
            case 19: return "diecinueve";
            default: return "";
        }
    }
    else if (var_n >= 20 && var_n < 30) {
        if (var_n == 20) return "veinte";
        return "veinti" + unidades(var_n - 20);
    }
    else {
        int var_d_idx = var_n / 10;
        int var_u_idx = var_n % 10;
        string var_decena_str = "";
        switch (var_d_idx) {
            case 3: var_decena_str = "treinta"; break;
            case 4: var_decena_str = "cuarenta"; break;
            case 5: var_decena_str = "cincuenta"; break;
            case 6: var_decena_str = "sesenta"; break;
            case 7: var_decena_str = "setenta"; break;
            case 8: var_decena_str = "ochenta"; break;
            case 9: var_decena_str = "noventa"; break;
        }
        if (var_u_idx == 0) return var_decena_str;
        return var_decena_str + " y " + unidades(var_u_idx);
    }
}

string centenas(int var_n) {
    if (var_n == 100) return "cien";
    else if (var_n > 100 && var_n < 1000) {
        int var_c_idx = var_n / 100;
        int var_resto = var_n % 100;
        string var_centena_str = "";
        switch (var_c_idx) {
            case 1: var_centena_str = "ciento"; break;
            case 2: var_centena_str = "doscientos"; break;
            case 3: var_centena_str = "trescientos"; break;
            case 4: var_centena_str = "cuatrocientos"; break;
            case 5: var_centena_str = "quinientos"; break;
            case 6: var_centena_str = "seiscientos"; break;
            case 7: var_centena_str = "setecientos"; break;
            case 8: var_centena_str = "ochocientos"; break;
            case 9: var_centena_str = "novecientos"; break;
        }
        if (var_resto == 0) return var_centena_str;
        return var_centena_str + " " + decenas(var_resto);
    }
    else return decenas(var_n);
}

string miles(int var_n) {
    if (var_n == 1000) return "mil";
    else if (var_n > 1000 && var_n <= 10000) {
        int var_m_idx = var_n / 1000;
        int var_resto = var_n % 1000;
        string var_miles_str = "";
        if (var_m_idx == 1) var_miles_str = "mil";
        else if (var_m_idx == 10) return "diez mil";
        else var_miles_str = unidades(var_m_idx) + " mil";
        if (var_resto == 0) return var_miles_str;
        return var_miles_str + " " + centenas(var_resto);
    }
    else return centenas(var_n);
}

string numeroALetra(int var_n) {
    if (var_n == 10000) return "diez mil";
    else if (var_n >= 1000 && var_n < 10000) return miles(var_n);
    else if (var_n >= 1 && var_n < 1000) return centenas(var_n);
    else return "Numero fuera de rango";
}

int main() {
    for (int i = 1; i <= 10000; i++) {
        cout << i << ": " << numeroALetra(i) << endl;
    }
    return 0;
}
