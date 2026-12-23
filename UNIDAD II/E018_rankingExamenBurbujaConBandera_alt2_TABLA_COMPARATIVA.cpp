//Problema: "El ranking del primer examen"
#include <iostream>
#include <string>
using namespace std;

const int const_n=8;
const int const_nota_aprobatoria=11;

void bubbleSort(int var_v[], int var_n, long &var_comparaciones, long &var_intercambios, int &var_pasadas) {
    int i=0;
    bool var_hubo_cambio;

    var_comparaciones=0;
    var_intercambios=0;
    var_pasadas=0;

    do {
        var_hubo_cambio=false;
        var_pasadas++;

        for(int j=0;j<var_n-1-i;j++) {
            var_comparaciones++;

            if(var_v[j]<var_v[j+1]) {
                int var_aux=var_v[j];
                var_v[j]=var_v[j+1];
                var_v[j+1]=var_aux;

                var_intercambios++;
                var_hubo_cambio=true;
            }
        }

        i++;
    } while(var_hubo_cambio && i<var_n-1);
}

void mostrarNotas(int var_v[], int var_n) {
    for(int i=0;i<var_n;i++)
        cout<<var_v[i]<<" ";

    cout<<"\n";
}

void mostrarRanking(int var_v[], int var_n) {
    cout<<"Puesto\tNota\tEstado\n";
    cout<<"------\t----\t------\n";

    for(int i=0;i<var_n;i++) {
        cout<<i+1<<"\t"<<var_v[i]<<"\t";

        if(var_v[i]>=const_nota_aprobatoria)
            cout<<"Aprobado";
        else
            cout<<"Desaprobado";

        cout<<"\n";
    }
}

void analizar(string var_titulo, int var_original[], int var_n, long &var_comparaciones, long &var_intercambios, int &var_pasadas) {
    int var_v[const_n];
    int var_aprobados=0;
    double var_suma=0;

    for(int i=0;i<var_n;i++)
        var_v[i]=var_original[i];

    cout<<var_titulo<<"\n";

    cout<<"Notas antes de ordenar: ";
    mostrarNotas(var_v,var_n);
    cout<<"\n";

    bubbleSort(var_v,var_n,var_comparaciones,var_intercambios,var_pasadas);

    cout<<"RANKING (mayor a menor)\n";
    mostrarRanking(var_v,var_n);
    cout<<"\n";

    for(int i=0;i<var_n;i++) {
        var_suma=var_suma+var_v[i];

        if(var_v[i]>=const_nota_aprobatoria)
            var_aprobados++;
    }

    cout<<"Promedio del grupo: "<<var_suma/var_n<<"\n";
    cout<<"Aprobaron: "<<var_aprobados<<" de "<<var_n<<"\n";
    cout<<"Desaprobaron: "<<var_n-var_aprobados<<"\n";
    cout<<"\n";

    cout<<"Comparaciones\tIntercambios\tPasadas\n";
    cout<<var_comparaciones<<"\t\t"<<var_intercambios<<"\t\t"<<var_pasadas<<"\n";
    cout<<"\n";
}

int main() {
    int var_notas[const_n]={12,17,9,15,20,11,14,8};
    int var_mejor[const_n]={20,17,15,14,12,11,9,8};
    int var_peor[const_n]={8,9,11,12,14,15,17,20};

    long var_comp[3];
    long var_inter[3];
    int var_pas[3];

    analizar("ESCENARIO 1: Notas reales del grupo",var_notas,const_n,var_comp[0],var_inter[0],var_pas[0]);
    analizar("ESCENARIO 2: Mejor caso (ya ordenadas)",var_mejor,const_n,var_comp[1],var_inter[1],var_pas[1]);
    analizar("ESCENARIO 3: Peor caso (al reves)",var_peor,const_n,var_comp[2],var_inter[2],var_pas[2]);

    cout<<"TABLA COMPARATIVA\n";
    cout<<"Caso\tComp.\tInterc.\tPasadas\n";
    cout<<"Real\t"<<var_comp[0]<<"\t"<<var_inter[0]<<"\t"<<var_pas[0]<<"\n";
    cout<<"Mejor\t"<<var_comp[1]<<"\t"<<var_inter[1]<<"\t"<<var_pas[1]<<"\n";
    cout<<"Peor\t"<<var_comp[2]<<"\t"<<var_inter[2]<<"\t"<<var_pas[2]<<"\n";

    return 0;
}