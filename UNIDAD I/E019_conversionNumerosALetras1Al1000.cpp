// Programa: Conversion de Numeros a Letras (rango 1 a 1000)
// Funcion : Solicita un numero entre 1 y 1000 y lo muestra en palabras en espanol, usando if/else if y switch para centenas, decenas y unidades.
#include <iostream>
using namespace std;

int main() {
    int var_num;
    cout << "\n CONVERTIR NUMEROS A PALABRAS\n" << endl;
    cout << "\n Ingrese un numero entre 1 y 1000: " << endl;
    cin >> var_num;

    if (var_num < 1 || var_num > 1000)
        cout << "\n ERROR: El numero ingresado esta fuera del rango permitido(1-1000)" << endl;
    else {
        cout << "\n El numero en palabras es: ";
        if (var_num == 1000) cout << "Mil" << endl;
        else {
            int var_centenas = var_num / 100;
            int var_resto = var_num % 100;
            if (var_centenas > 0) {
                if (var_num == 100) cout << "Cien";
                else {
                    switch (var_centenas) {
                        case 1: cout << "Ciento"; break;
                        case 2: cout << "Doscientos"; break;
                        case 3: cout << "Trescientos"; break;
                        case 4: cout << "Cuatrocientos"; break;
                        case 5: cout << "Quinientos"; break;
                        case 6: cout << "Seiscientos"; break;
                        case 7: cout << "Setecientos"; break;
                        case 8: cout << "Ochocientos"; break;
                        case 9: cout << "Novecientos"; break;
                    }
                    if (var_resto > 0) cout << " ";
                }
            }
            if (var_num != 100 && var_resto > 0) {
                if (var_resto >= 10 && var_resto <= 29) {
                    switch (var_resto) {
                        case 10: cout << "Diez"; break;
                        case 11: cout << "Once"; break;
                        case 12: cout << "Doce"; break;
                        case 13: cout << "Trece"; break;
                        case 14: cout << "Catorce"; break;
                        case 15: cout << "Quince"; break;
                        case 16: cout << "Dieciseis"; break;
                        case 17: cout << "Diecisiete"; break;
                        case 18: cout << "Dieciocho"; break;
                        case 19: cout << "Diecinueve"; break;
                        case 20: cout << "Veinte"; break;
                        case 21: cout << "Veintiuno"; break;
                        case 22: cout << "Veintidos"; break;
                        case 23: cout << "Veintitres"; break;
                        case 24: cout << "Veinticuatro"; break;
                        case 25: cout << "Veinticinco"; break;
                        case 26: cout << "Veintiseis"; break;
                        case 27: cout << "Veintisiete"; break;
                        case 28: cout << "Veintiocho"; break;
                        case 29: cout << "Veintinueve"; break;
                    }
                }
                else if (var_resto < 10) {
                    switch (var_resto) {
                        case 1: cout << "Uno"; break;
                        case 2: cout << "Dos"; break;
                        case 3: cout << "Tres"; break;
                        case 4: cout << "Cuatro"; break;
                        case 5: cout << "Cinco"; break;
                        case 6: cout << "Seis"; break;
                        case 7: cout << "Siete"; break;
                        case 8: cout << "Ocho"; break;
                        case 9: cout << "Nueve"; break;
                    }
                }
                else {
                    int var_decenas = var_resto / 10;
                    int var_unidades = var_resto % 10;
                    switch (var_decenas) {
                        case 3: cout << "Treinta"; break;
                        case 4: cout << "Cuarenta"; break;
                        case 5: cout << "Cincuenta"; break;
                        case 6: cout << "Sesenta"; break;
                        case 7: cout << "Setenta"; break;
                        case 8: cout << "Ochenta"; break;
                        case 9: cout << "Noventa"; break;
                    }
                    if (var_unidades > 0) cout << " y ";
                    switch (var_unidades) {
                        case 1: cout << "Uno"; break;
                        case 2: cout << "Dos"; break;
                        case 3: cout << "Tres"; break;
                        case 4: cout << "Cuatro"; break;
                        case 5: cout << "Cinco"; break;
                        case 6: cout << "Seis"; break;
                        case 7: cout << "Siete"; break;
                        case 8: cout << "Ocho"; break;
                        case 9: cout << "Nueve"; break;
                    }
                }
            }
            cout << endl;
        }
    }

    cout << "\n Presione Enter para finalizar";
    cin.ignore();
    cin.get();
    return 0;
}
