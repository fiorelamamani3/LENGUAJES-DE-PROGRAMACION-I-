// Programa: Calculo del IGV de un Producto
// Funcion : Solicita el precio base de un producto y calcula el IGV (18%) y el precio final con IGV incluido, mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    const double const_igv = 0.18;
    double var_precio_base, var_igv, var_precio_final;

    cout << "Ingrese el precio base del producto: ";
    cin >> var_precio_base;

    var_igv = var_precio_base * const_igv;
    var_precio_final = var_precio_base + var_igv;

    cout << "El IGV (18%) es: " << var_igv << endl;
    cout << "El precio final con IGV es: " << var_precio_final << endl;

    return 0;
}
