#include<iostream>
using namespace std;

int factorial(int var_n){    
	if (var_n == 0)
		return 1;
	else
		return factorial(var_n-1)*var_n;
}

int main ()
{
	int var_n;
	
	cout << "Ingrese un numero entero y positivo n: " << endl;   
	cin >> var_n;
	
	cout << "El factorial de " << var_n << " es : " << factorial(var_n) << endl;  
	return 0;                  
}
