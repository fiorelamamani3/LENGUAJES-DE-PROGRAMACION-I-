#include <iostream>
using namespace std;

int main() {
    double var_suma = 0,var_alto_c=0;
    double var_consumo=0;

    cout << "CONSUMO DE kWh UN HOGAR DURANTE 7 DIAS" << endl;

    for (int i = 1; i <= 7; i++) {
    	cout << "Ingrese el consumo en kWh dia " << i << ": "<<endl;
    	cin >> var_consumo;
        var_suma = var_suma + var_consumo;
        
        if (var_consumo > 15) {
            var_alto_c += 1;
        }
    }
    
    double var_prom = var_suma / 7
	;

    cout << "Consumo acumulado total de la semana: " << var_suma << endl;
	cout << "El promedio diario: " << var_prom << endl;
	cout << "Cantidad de dias con exceso de consumo: " << var_alto_c << endl;

    return 0;
}