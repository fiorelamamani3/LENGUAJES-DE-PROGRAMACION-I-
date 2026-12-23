// Programa: Compatibilidad Sanguinea (version con bandera bool y string)
// Funcion : Solicita el tipo de sangre del donante y receptor (8 tipos), determina si la donacion es compatible con switch anidados y una bandera bool, y muestra el resultado unificado al final usando string.
#include <iostream>
#include <string>
using namespace std;

int main() {
    int var_opcion_donante, var_opcion_receptor;
    string var_donante, var_receptor;
    bool var_compatible = false;

    cout << "=== Consulta de Compatibilidad Sanguinea ===\n\n";
    cout << "Tipos de sangre disponibles:\n";
    cout << "1. O-\n2. O+\n3. A-\n4. A+\n5. B-\n6. B+\n7. AB-\n8. AB+\n\n";

    cout << "Seleccione el tipo de sangre del DONANTE: ";
    cin >> var_opcion_donante;
    cout << "Seleccione el tipo de sangre del RECEPTOR: ";
    cin >> var_opcion_receptor;

    switch (var_opcion_donante) {
        case 1: var_donante = "O-"; var_compatible = true; break;
        case 2:
            var_donante = "O+";
            switch (var_opcion_receptor) {
                case 2: case 4: case 6: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 3:
            var_donante = "A-";
            switch (var_opcion_receptor) {
                case 3: case 4: case 7: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 4:
            var_donante = "A+";
            switch (var_opcion_receptor) {
                case 4: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 5:
            var_donante = "B-";
            switch (var_opcion_receptor) {
                case 5: case 6: case 7: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 6:
            var_donante = "B+";
            switch (var_opcion_receptor) {
                case 6: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 7:
            var_donante = "AB-";
            switch (var_opcion_receptor) {
                case 7: case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        case 8:
            var_donante = "AB+";
            switch (var_opcion_receptor) {
                case 8: var_compatible = true; break;
                default: var_compatible = false;
            }
            break;
        default: cout << "\nOpcion de donante invalida.\n"; return 1;
    }

    switch (var_opcion_receptor) {
        case 1: var_receptor = "O-"; break;
        case 2: var_receptor = "O+"; break;
        case 3: var_receptor = "A-"; break;
        case 4: var_receptor = "A+"; break;
        case 5: var_receptor = "B-"; break;
        case 6: var_receptor = "B+"; break;
        case 7: var_receptor = "AB-"; break;
        case 8: var_receptor = "AB+"; break;
        default: cout << "\nOpcion de receptor invalida.\n"; return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Donante: " << var_donante << "\n";
    cout << "Receptor: " << var_receptor << "\n";

    if (var_compatible)
        cout << "Compatibilidad: SI, la donacion es compatible.\n";
    else
        cout << "Compatibilidad: NO, la donacion NO es compatible.\n";

    return 0;
}
