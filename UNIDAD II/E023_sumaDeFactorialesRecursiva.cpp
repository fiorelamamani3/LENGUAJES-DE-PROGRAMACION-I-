#include<iostream>
using namespace std;

int factorial(int var_n){
	if (var_n == 0)
		return 1;
	else
		return factorial(var_n-1) * var_n;
}

int suma(int var_n){
	if (var_n == 0)                     
		return 0;
	else
		return factorial(var_n) + suma(var_n-1);   
}

int main ()
{
	int var_n;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> var_n;
	
	cout << "La suma de 1! + ... + " << var_n << "! es : " << suma(var_n) << endl;
	
	return 0;
}