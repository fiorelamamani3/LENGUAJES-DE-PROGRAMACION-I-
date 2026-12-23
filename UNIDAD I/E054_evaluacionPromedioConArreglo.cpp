// [CORREGIDO] sobraba un '-' al final de la declaracion (no compilaba)
#include <iostream>

using namespace std;

int main()
{
    int var_n = 0, i;
    double var_suma = 0, var_nota;
    
    cout << "Ingrese la cantidad de notas: "<<endl;
    cin >> var_n;
    
    double var_notas[var_n];
    
    for (i = 0; i < var_n; i++) {
        cout << "Ingrese la nota " << i + 1 << ": "<<endl;
        cin >> var_nota;
        var_notas[i] = var_nota;
        var_suma = var_suma + var_nota;
    }
    
    
    cout << "LA LISTA DE TODAS LAS NOTAS"<<endl;
    for (i = 0; i < var_n; i++) {
        cout << "Nota en indice [" << i << "]: " << var_notas[i] << endl;
    }
    
    cout << "El promedio de notas es: " << var_suma / var_n << endl;
    
    return 0;
}