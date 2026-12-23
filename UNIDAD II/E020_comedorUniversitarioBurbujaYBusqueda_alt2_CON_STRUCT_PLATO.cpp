#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int const_n = 8;

struct Plato{
	string var_nombre;
	double var_precio;
	int var_unidades;
	double var_ingreso;
};

// Datos del enunciado (en el orden de la pizarra)
Plato var_datos[const_n] = {
	{"Aji de gallina", 8, 45, 0},
	{"Chairo", 5, 60, 0},
	{"Trucha frita", 12, 25, 0},
	{"Lomo saltado", 10, 50, 0},
	{"Sopa de quinua", 4, 70, 0},
	{"Pollo broaster", 9, 40, 0},
	{"Cuy chactado", 25, 8, 0},
	{"Tallarin saltado", 7, 30, 0}
};

const double const_limite = 250;

void copiar(Plato var_origen[], Plato var_destino[]){
	for(int i = 0; i < const_n; i++){
		var_destino[i] = var_origen[i];
	}
}

void mostrar(string var_titulo, Plato var_a[]){
	cout << var_titulo << endl;
	for(int i = 0; i < const_n; i++){
		cout << "  " << (i + 1) << ". " << left << setw(18) << var_a[i].var_nombre << right
			<< "S/ " << setw(6) << var_a[i].var_ingreso << "  (" << var_a[i].var_unidades << " und)" << endl;
	}
}

// Criterios: 1) mayor ingreso, 2) si empatan, mayor cantidad de unidades
bool debeIntercambiar(Plato var_x, Plato var_y){
	if(var_x.var_ingreso < var_y.var_ingreso){
		return true;
	}
	if(var_x.var_ingreso == var_y.var_ingreso && var_x.var_unidades < var_y.var_unidades){
		return true;
	}
	return false;
}

// Burbuja con bandera
void burbuja(Plato var_a[], int &var_comp, int &var_interc, int &var_pasadas){
	var_comp = 0;
	var_interc = 0;
	var_pasadas = 0;
	bool var_hubo_cambio = true;
	for(int i = 0; i < const_n - 1 && var_hubo_cambio; i++){
		var_hubo_cambio = false;
		var_pasadas++;
		for(int j = 0; j < const_n - 1 - i; j++){
			var_comp++;
			if(debeIntercambiar(var_a[j], var_a[j + 1])){
				Plato var_aux = var_a[j];
				var_a[j] = var_a[j + 1];
				var_a[j + 1] = var_aux;
				var_interc++;
				var_hubo_cambio = true;
			}
		}
	}
}

// Busqueda secuencial por nombre: devuelve puesto (1..N) o -1
int buscarPorNombre(Plato var_a[], string var_nombre, int &var_comp){
	var_comp = 0;
	for(int i = 0; i < const_n; i++){
		var_comp++;
		if(var_a[i].var_nombre == var_nombre){
			return i + 1;
		}
	}
	return -1;
}

// Primer plato del ranking con ingreso menor al limite
int buscarMenorLimite(Plato var_a[], int &var_comp){
	var_comp = 0;
	for(int i = 0; i < const_n; i++){
		var_comp++;
		if(var_a[i].var_ingreso < const_limite){
			return i + 1;
		}
	}
	return -1;
}

void probar(string var_nombre, Plato var_base[]){
	Plato var_a[const_n];
	int var_c, var_s, var_p;
	copiar(var_base, var_a);
	burbuja(var_a, var_c, var_s, var_p);
	cout << "\n--- " << var_nombre << " ---" << endl;
	cout << "Comparaciones: " << var_c << " | Intercambios: " << var_s << " | Pasadas: " << var_p << endl;
}

int main(){
	// 1. Ingreso de cada plato
	for(int i = 0; i < const_n; i++){
		var_datos[i].var_ingreso = var_datos[i].var_precio * var_datos[i].var_unidades;
	}
	cout << fixed << setprecision(2);
	cout << "=== 1. INGRESO DE CADA PLATO ===" << endl;
	for(int i = 0; i < const_n; i++){
		cout << left << setw(18) << var_datos[i].var_nombre << right << "S/ " << var_datos[i].var_precio
			<< " x " << var_datos[i].var_unidades << " = S/ " << var_datos[i].var_ingreso << endl;
	}

	// 2. Ranking con burbuja con bandera
	Plato var_ranking[const_n];
	int var_comp, var_interc, var_pasadas;
	copiar(var_datos, var_ranking);
	burbuja(var_ranking, var_comp, var_interc, var_pasadas);
	cout << "\n=== 2. RANKING (burbuja con bandera) ===" << endl;
	mostrar("Ranking:", var_ranking);

	// 3. Totales, promedio, platos sobre el promedio, plato mas vendido
	double var_total = 0;
	int var_unidades_totales = 0;
	for(int i = 0; i < const_n; i++){
		var_total += var_datos[i].var_ingreso;
		var_unidades_totales += var_datos[i].var_unidades;
	}
	double var_promedio = var_total / const_n;
	int var_sobre = 0;
	int var_mas_vendido = 0;
	for(int i = 0; i < const_n; i++){
		if(var_datos[i].var_ingreso > var_promedio){
			var_sobre++;
		}
		if(var_datos[i].var_unidades > var_datos[var_mas_vendido].var_unidades){
			var_mas_vendido = i;
		}
	}
	cout << "\n=== 3. ESTADISTICAS ===" << endl;
	cout << "Ingreso total: S/ " << var_total << endl;
	cout << "Ingreso promedio: S/ " << var_promedio << endl;
	cout << "Platos que superan el promedio: " << var_sobre << endl;
	cout << "Unidades totales: " << var_unidades_totales << endl;
	cout << "Plato mas vendido: " << var_datos[var_mas_vendido].var_nombre << " (" << var_datos[var_mas_vendido].var_unidades << " und)" << endl;

	// 4. Busquedas secuenciales sobre el ranking
	int var_cb;
	cout << "\n=== 4. BUSQUEDA SECUENCIAL ===" << endl;
	string var_buscado1 = "Lomo saltado";
	string var_buscado2 = "Pizza";
	int var_pos = buscarPorNombre(var_ranking, var_buscado1, var_cb);
	cout << "(a) '" << var_buscado1 << "': ";
	if(var_pos != -1){
		cout << "puesto " << var_pos << " (" << var_cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << var_cb << " comparaciones)" << endl;
	}
	var_pos = buscarPorNombre(var_ranking, var_buscado2, var_cb);
	cout << "(a) '" << var_buscado2 << "': ";
	if(var_pos != -1){
		cout << "puesto " << var_pos << " (" << var_cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << var_cb << " comparaciones)" << endl;
	}
	var_pos = buscarMenorLimite(var_ranking, var_cb);
	cout << "(b) Primer plato con ingreso < S/ " << const_limite << ": ";
	if(var_pos != -1){
		cout << var_ranking[var_pos - 1].var_nombre << " en el puesto " << var_pos << " (" << var_cb << " comparaciones)" << endl;
	}
	else{
		cout << "ninguno (" << var_cb << " comparaciones)" << endl;
	}

	// 5. Conteos y escenarios extra
	cout << "\n=== 5. COMPARACIONES, INTERCAMBIOS Y PASADAS ===" << endl;
	cout << "Lista original -> Comparaciones: " << var_comp << " | Intercambios: " << var_interc << " | Pasadas: " << var_pasadas << endl;

	Plato var_ya_ordenado[const_n];
	Plato var_invertido[const_n];
	copiar(var_ranking, var_ya_ordenado);
	for(int i = 0; i < const_n; i++){
		var_invertido[i] = var_ranking[const_n - 1 - i];
	}
	probar("Escenario: ya ordenado", var_ya_ordenado);
	probar("Escenario: invertido", var_invertido);

	return 0;
}