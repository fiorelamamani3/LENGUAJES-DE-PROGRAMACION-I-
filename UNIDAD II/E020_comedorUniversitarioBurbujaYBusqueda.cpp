#include <iostream>
#include <iomanip>
using namespace std;

// ORDENAMIENTO BURBUJA CON BANDERA
void burbuja(string var_p[], int var_precio[], int var_u[],
             int var_ing[], int var_n, int &var_comp,
             int &var_inter, int &var_pasadas) {

    var_comp=0;
    var_inter=0;
    var_pasadas=0;
    bool var_bandera=true;

    while(var_bandera && var_pasadas<var_n-1) {
        var_bandera=false;
        var_pasadas++;

        for(int j=0; j<var_n-var_pasadas; j++) {
            var_comp++;

            if(var_ing[j]<var_ing[j+1] ||
              (var_ing[j]==var_ing[j+1] && var_u[j]<var_u[j+1])) {

                int var_aux=var_ing[j];
                var_ing[j]=var_ing[j+1];
                var_ing[j+1]=var_aux;

                var_aux=var_precio[j];
                var_precio[j]=var_precio[j+1];
                var_precio[j+1]=var_aux;

                var_aux=var_u[j];
                var_u[j]=var_u[j+1];
                var_u[j+1]=var_aux;

                string var_temp=var_p[j];
                var_p[j]=var_p[j+1];
                var_p[j+1]=var_temp;

                var_inter++;
                var_bandera=true;
            }
        }
    }
}

// MOSTRAR TABLA
void mostrar(string var_p[], int var_precio[], int var_u[],
             int var_ing[], int var_n) {

    cout << "\n";
    cout << left << setw(22) << "PLATO"
         << setw(12) << "PRECIO"
         << setw(12) << "UNIDADES"
         << "INGRESO\n";

    cout << "--------------------------------------------------\n";

    for(int i=0; i<var_n; i++) {
        cout << left << setw(22) << var_p[i]
             << setw(12) << var_precio[i]
             << setw(12) << var_u[i]
             << var_ing[i] << endl;
    }
}

// PROCESAR ESCENARIOS
void escenario(string var_nombre, string var_p[],
               int var_precio[], int var_u[], int var_ing[], int var_n) {

    int var_c, var_in, var_pa;

    cout << "\n========================================";
    cout << "\n" << var_nombre;
    cout << "\n========================================";

    burbuja(var_p,var_precio,var_u,var_ing,var_n,var_c,var_in,var_pa);

    mostrar(var_p,var_precio,var_u,var_ing,var_n);

    cout << "\nComparaciones: " << var_c;
    cout << "\nIntercambios: " << var_in;
    cout << "\nPasadas: " << var_pa << endl;
}

int main() {
    const int const_n=8;

    string var_platos[8]={
        "Aji de gallina","Chairo","Trucha frita",
        "Lomo saltado","Sopa de quinua",
        "Pollo broaster","Cuy chactado",
        "Tallarin saltado"
    };

    int var_precio[8]={8,5,12,10,4,9,25,7};
    int var_unidades[8]={45,60,25,50,70,40,8,30};
    int var_ingreso[8];

    int var_total=0, var_total_u=0, var_mayores=0;
    int var_mayor=0, var_pos=0;

    cout << "\n========================================";
    cout << "\n       MENU DEL COMEDOR UNIVERSITARIO";
    cout << "\n========================================";

    // CALCULAR INGRESOS
    for(int i=0; i<const_n; i++) {
        var_ingreso[i]=var_precio[i]*var_unidades[i];
        var_total+=var_ingreso[i];
        var_total_u+=var_unidades[i];

        if(var_unidades[i]>var_unidades[var_mayor])
            var_mayor=i;
    }

    cout << "\n\nVENTAS DE LA SEMANA";
    mostrar(var_platos,var_precio,var_unidades,var_ingreso,const_n);

    // ESTADISTICAS
    float var_promedio=(float)var_total/const_n;

    for(int i=0; i<const_n; i++)
        if(var_ingreso[i]>var_promedio)
            var_mayores++;

    cout << "\n========================================";
    cout << "\n             ESTADISTICAS";
    cout << "\n========================================";

    cout << "\nIngreso total: S/ " << var_total;
    cout << "\nPromedio: S/ " << fixed << setprecision(2) << var_promedio;
    cout << "\nPlatos sobre el promedio: " << var_mayores;
    cout << "\nUnidades totales: " << var_total_u;
    cout << "\nPlato mas vendido: " << var_platos[var_mayor];
    cout << "\nUnidades vendidas: " << var_unidades[var_mayor];

    // BUSQUEDA SECUENCIAL
    cout << "\n\n========================================";
    cout << "\n          BUSQUEDA SECUENCIAL";
    cout << "\n========================================";

    string var_buscar="Trucha frita";
    int var_encontrado=-1;

    for(int i=0; i<const_n; i++) {
        if(var_platos[i]==var_buscar) {
            var_encontrado=i;
            break;
        }
    }

    cout << "\nBuscar: " << var_buscar;

    if(var_encontrado!=-1)
        cout << "\nEncontrado en orden original: " << var_encontrado+1;
    else
        cout << "\nNo encontrado";

    var_buscar="Arroz chaufa";
    var_encontrado=-1;

    for(int i=0; i<const_n; i++)
        if(var_platos[i]==var_buscar) {
            var_encontrado=i;
            break;
        }

    cout << "\nBuscar: " << var_buscar;

    if(var_encontrado==-1)
        cout << "\nNo encontrado";

    // COPIAS PARA ORDENAR
    string var_p[8];
    int var_pr[8], var_u[8], var_ing[8];

    for(int i=0; i<const_n; i++) {
        var_p[i]=var_platos[i];
        var_pr[i]=var_precio[i];
        var_u[i]=var_unidades[i];
        var_ing[i]=var_precio[i]*var_unidades[i];
    }

    int var_c,var_in,var_pa;

    burbuja(var_p,var_pr,var_u,var_ing,const_n,var_c,var_in,var_pa);

    cout << "\n\n========================================";
    cout << "\n          RANKING DE INGRESOS";
    cout << "\n========================================";

    mostrar(var_p,var_pr,var_u,var_ing,const_n);

    cout << "\nComparaciones: " << var_c;
    cout << "\nIntercambios: " << var_in;
    cout << "\nPasadas: " << var_pa;

    // PRIMER INGRESO MENOR A 250
    cout << "\n\nPRIMER PLATO CON INGRESO MENOR A S/ 250";

    for(int i=0; i<const_n; i++) {
        if(var_ing[i]<250) {
            cout << "\nPlato: " << var_p[i];
            cout << "\nPuesto: " << i+1;
            cout << "\nIngreso: S/ " << var_ing[i];
            break;
        }
    }

    // MEJOR CASO
    string var_pm[8];
    int var_prm[8], var_um[8], var_im[8];

    for(int i=0; i<const_n; i++) {
        var_pm[i]=var_p[i];
        var_prm[i]=var_pr[i];
        var_um[i]=var_u[i];
        var_im[i]=var_ing[i];
    }

    escenario("MEJOR CASO: YA ORDENADO",
              var_pm,var_prm,var_um,var_im,const_n);

    // PEOR CASO: INVERTIDO
    string var_pi[8];
    int var_pri[8], var_ui[8], var_ii[8];

    for(int i=0; i<const_n; i++) {
        int j=const_n-1-i;
        var_pi[i]=var_p[j];
        var_pri[i]=var_pr[j];
        var_ui[i]=var_u[j];
        var_ii[i]=var_ing[j];
    }

    escenario("PEOR CASO: INVERTIDO",
              var_pi,var_pri,var_ui,var_ii,const_n);

    cout << "\n========================================";
    cout << "\n             FIN DEL PROGRAMA";
    cout << "\n========================================\n";

    return 0;
}