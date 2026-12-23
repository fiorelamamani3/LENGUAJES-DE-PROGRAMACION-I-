// Programa: Clasificacion de Glucosa (version basica)
// Funcion : Solicita el nivel de glucosa en sangre (mg/dL) y lo clasifica en 4 categorias (Hipoglucemia, Normal, Prediabetes, Posible Diabetes) usando if/else if para asignar la categoria y switch para mostrarla.
#include <iostream>
using namespace std;

int main() {
    float var_glucosa;
    int var_categoria;

    cout << "Ingrese el nivel de glucosa en sangre (mg/dL): ";
    cin >> var_glucosa;

    if (var_glucosa < 70) var_categoria = 1;
    else if (var_glucosa < 100) var_categoria = 2;
    else if (var_glucosa < 126) var_categoria = 3;
    else var_categoria = 4;

    switch (var_categoria) {
        case 1: cout << "\nResultado: HIPOGLUCEMIA" << endl; break;
        case 2: cout << "\nResultado: GLUCOSA NORMAL" << endl; break;
        case 3: cout << "\nResultado: GLUCOSA ELEVADA / PREDIABETES" << endl; break;
        case 4: cout << "\nResultado: POSIBLE DIABETES" << endl; break;
        default: cout << "Categoria no valida." << endl;
    }

    return 0;
}
