#include <iostream>

using namespace std;

int main()
{
    int i = 1;
    char var_respuesta;

    do {
        cout << "Numero: " << i << endl;
        i=i+1;
        cout << "Desea imprimir el siguiente numero? (s/n): ";
        cin >> var_respuesta;
		} while (var_respuesta == 'S' || var_respuesta == 's');
		
		return 0;
		
}