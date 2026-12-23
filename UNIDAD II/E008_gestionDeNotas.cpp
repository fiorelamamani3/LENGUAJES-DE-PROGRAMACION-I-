#include <iostream>
using namespace std;

int main() {
    int var_n, i, var_aprobados=0, var_desaprobados=0;
    double var_notas[30], var_suma=0, var_promedio, var_mayor, var_menor;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
    	cout << "GESTIONN DE NOTAS " << endl;
        cout << "\nIngrese la cantidad de estudiantes (1-30): "; cin >> var_n;
        if(var_n<1 || var_n>30)
            cout << "Error: N debe estar entre 1 y 30.\n";
    } while(var_n<1 || var_n>30);

    cout<<"\n";

    for(i=0;i<var_n;i++) {
        do {
            cout<<"Nota del estudiante "<<i+1<<": ";
            cin>>var_notas[i];
            if(var_notas[i]<0 || var_notas[i]>20)
                cout<<"Error: la nota debe estar entre 0 y 20.\n";
        } while(var_notas[i]<0 || var_notas[i]>20);
    }

    var_mayor=var_notas[0];
    var_menor=var_notas[0];

    for(i=0;i<var_n;i++) {
        var_suma+=var_notas[i];

        if(var_notas[i]>var_mayor)
            var_mayor=var_notas[i];

        if(var_notas[i]<var_menor)
            var_menor=var_notas[i];

        if(var_notas[i]>=10.5)
            var_aprobados++;
        else
            var_desaprobados++;
    }

    var_promedio=var_suma/var_n;

    cout<<"\n RESULTADOS \n";
    cout<<"Promedio general:\t"<<var_promedio<<"\n";
    cout<<"Nota mas alta:\t\t"<<var_mayor<<"\n";
    cout<<"Nota mas baja:\t\t"<<var_menor<<"\n";
    cout<<"Aprobados:\t\t"<<var_aprobados<<"\n";
    cout<<"Desaprobados:\t\t"<<var_desaprobados<<"\n";

    return 0;
}
