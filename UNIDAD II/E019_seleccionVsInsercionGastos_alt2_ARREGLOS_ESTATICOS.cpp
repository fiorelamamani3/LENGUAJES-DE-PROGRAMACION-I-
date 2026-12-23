#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int const_n = 7;
string var_dias[const_n] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};

void mostrar(string var_titulo, int var_a[]){
	cout << var_titulo;
	for(int i = 0; i < const_n; i++){
		cout << var_a[i] << " ";
	}
	cout << endl;
}

void copiar(int var_origen[], int var_destino[]){
	for(int i = 0; i < const_n; i++){
		var_destino[i] = var_origen[i];
	}
}

// Seleccion: mayor a menor
void seleccion(int var_a[], int &var_comp, int &var_interc){
	var_comp = 0;
	var_interc = 0;
	for(int i = 0; i < const_n - 1; i++){
		int var_pos = i;
		for(int j = i + 1; j < const_n; j++){
			var_comp++;
			if(var_a[j] > var_a[var_pos]){
				var_pos = j;
			}
		}
		if(var_pos != i){
			int var_aux = var_a[i];
			var_a[i] = var_a[var_pos];
			var_a[var_pos] = var_aux;
			var_interc++;
		}
	}
}

// Insercion: mayor a menor (desplazamientos = movimientos)
void insercion(int var_a[], int &var_comp, int &var_mov){
	var_comp = 0;
	var_mov = 0;
	for(int i = 1; i < const_n; i++){
		int var_clave = var_a[i];
		int j = i - 1;
		while(j >= 0){
			var_comp++;
			if(var_a[j] < var_clave){
				var_a[j + 1] = var_a[j];
				var_mov++;
				j--;
			}
			else{
				break;
			}
		}
		var_a[j + 1] = var_clave;
	}
}

// Busqueda secuencial del gasto maximo en la lista original
int buscarMayor(int var_a[], int &var_comp){
	var_comp = 0;
	int var_maximo = var_a[0];
	int var_pos = 0;
	for(int i = 1; i < const_n; i++){
		var_comp++;
		if(var_a[i] > var_maximo){
			var_maximo = var_a[i];
			var_pos = i;
		}
	}
	return var_pos;
}

void probar(string var_nombre, int var_base[]){
	int var_a[const_n], var_b[const_n];
	int var_cs, var_is, var_ci, var_mi;
	copiar(var_base, var_a);
	copiar(var_base, var_b);
	seleccion(var_a, var_cs, var_is);
	insercion(var_b, var_ci, var_mi);
	cout << "\n--- " << var_nombre << " ---" << endl;
	mostrar("Entrada:    ", var_base);
	mostrar("Seleccion:  ", var_a);
	cout << "  Comparaciones: " << var_cs << " | Intercambios: " << var_is << endl;
	mostrar("Insercion:  ", var_b);
	cout << "  Comparaciones: " << var_ci << " | Desplazamientos: " << var_mi << endl;
}

int main(){
	int var_gastos[const_n] = {12, 5, 20, 8, 15, 3, 10};
	int var_orden[const_n];

	// 1. Ordenar con seleccion
	copiar(var_gastos, var_orden);
	int var_comp_s, var_int_s;
	seleccion(var_orden, var_comp_s, var_int_s);
	cout << "=== 1. ORDENAMIENTO POR SELECCION (mayor a menor) ===" << endl;
	mostrar("Original: ", var_gastos);
	mostrar("Ordenado: ", var_orden);

	// 2. Total, promedio, dias sobre el promedio
	int var_total = 0;
	for(int i = 0; i < const_n; i++){
		var_total += var_gastos[i];
	}
	double var_promedio = (double)var_total / const_n;
	int var_sobre = 0;
	for(int i = 0; i < const_n; i++){
		if(var_gastos[i] > var_promedio){
			var_sobre++;
		}
	}
	cout << "\n=== 2. ESTADISTICAS ===" << endl;
	cout << "Total: S/ " << var_total << endl;
	cout << fixed << setprecision(2);
	cout << "Promedio: S/ " << var_promedio << endl;
	cout << "Dias por encima del promedio: " << var_sobre << endl;

	// 3. Busqueda secuencial
	int var_comp_b;
	int var_pos = buscarMayor(var_gastos, var_comp_b);
	cout << "\n=== 3. BUSQUEDA SECUENCIAL ===" << endl;
	cout << "Gasto mas alto: S/ " << var_gastos[var_pos] << " el dia " << var_dias[var_pos] << " (" << var_comp_b << " comparaciones)" << endl;

	// 4. Seleccion vs insercion
	int var_b[const_n], var_comp_i, var_mov_i;
	copiar(var_gastos, var_b);
	insercion(var_b, var_comp_i, var_mov_i);
	cout << "\n=== 4. SELECCION vs INSERCION (lista original) ===" << endl;
	cout << "Seleccion -> Comparaciones: " << var_comp_s << " | Intercambios: " << var_int_s << endl;
	cout << "Insercion -> Comparaciones: " << var_comp_i << " | Desplazamientos: " << var_mov_i << endl;

	// 5. Escenarios extra
	int var_ya_ordenado[const_n] = {20, 15, 12, 10, 8, 5, 3};
	int var_invertido[const_n] = {3, 5, 8, 10, 12, 15, 20};
	cout << "\n=== 5. ESCENARIOS EXTRA ===";
	probar("Ya ordenado (mayor a menor)", var_ya_ordenado);
	probar("Invertido (menor a mayor)", var_invertido);

	return 0;
}