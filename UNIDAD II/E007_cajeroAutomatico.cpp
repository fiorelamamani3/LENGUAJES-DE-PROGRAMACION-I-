#include <iostream>
#include <iomanip>

using namespace std;

void retiro(float & var_saldo) {
    float var_monto;
	cout << "CAJERO UTOMATICO" << endl;
    cout << "Ingrese el monto a retirar: S/ ";
    cin >> var_monto;
    
    if (var_monto <= 0) {
        cout << "Error: El monto debe ser mayor a 0.\n";
    } else if (var_monto > var_saldo) {
        cout << "Error: Fondos insuficientes. Saldo disponible: S/ " << var_saldo << "\n";
    } else {
        var_saldo -= var_monto;
        cout << "Retiro exitoso. Nuevo saldo: S/ " << var_saldo << "\n";
    }
}
int main() {
	float var_saldo = 2000.00f;
	int var_opcion;
    cout << fixed << setprecision(2);
	cout << "CAJERO AUTOMATICO" << endl;
    while (true) {
        cout << "\n[1] Consultar saldo\n[2] Retirar dinero\n[3] Salir\nElija una opcion: ";
        cin >> var_opcion;
        if (var_opcion == 1)
            cout << "Su saldo actual es: S/ " << var_saldo << "\n";
        else if (var_opcion == 2) 
            retiro(var_saldo);
        else if (var_opcion == 3) 
            cout << "Hasta luego!\n";
            break;
    }
    return 0;
}