#include <iostream>

void imprimirNumeros(int var_inicio, int var_fin); // Declaración de prototipo

int main() {
    imprimirNumeros(1, 10);
    return 0; //falta
}

// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int var_inicio, int var_fin) { //funcion
    for (int i = var_inicio; i <= var_fin; ++i) {
        std::cout << i << " ";
    }
    std::cout << std::endl;
}