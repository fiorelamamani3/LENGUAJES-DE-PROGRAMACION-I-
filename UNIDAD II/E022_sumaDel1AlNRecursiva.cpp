// [CORREGIDO] faltaba la llave final '}' del main (programa incompleto)
#include<iostream>
using namespace std;

int suma(int var_n){
	if (var_n == 0)                
		return 0;
	else
		return suma(var_n-1) + var_n;  
}

int main ()
{
	int var_n;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> var_n;
	
	cout << "La suma de 1 a " << var_n << " es : " << suma(var_n) << endl;
	return 0;
}
