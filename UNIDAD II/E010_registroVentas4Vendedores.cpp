#include <iostream>
using namespace std;

int main() {
    double var_ventas[4][7], var_total_vendedor[4]={0,0,0,0}, var_total_dia[7]={0,0,0,0,0,0,0};
    double var_total_semana=0;
    int i, j;

    cout.setf(ios::fixed);
    cout.precision(2);

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            do {
            	cout << "REGISTRO DE VENTAS DE 4 VENDEDORES DURANTE LOS 7 DIAS DE LA SEMANA" << endl;
                cout << "Venta del vendedor " << i + 1 << " en el dia "<< j + 1 << ": S/ ";
                cin>>var_ventas[i][j];
                if(var_ventas[i][j]<0)
                    cout<<"Error: El monto no puede ser negativo.\n";
            } while(var_ventas[i][j]<0);
        }
        cout<<"\n";
    }

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            var_total_vendedor[i]+=var_ventas[i][j];
            var_total_dia[j]+=var_ventas[i][j];
            var_total_semana=var_total_semana+var_ventas[i][j];
        }
    }

    cout<<" MATRIZ DE VENTAS (S/) \n";
    cout<<"\tD1\tD2\tD3\tD4\tD5\tD6\tD7\n";
    for(i=0;i<4;i++) {
        cout<<"V"<<i+1<<"\t";
        for(j=0;j<7;j++)
            cout<<var_ventas[i][j]<<"\t";
        cout<<"\n";
    }

    cout<<"\n TOTAL POR VENDEDOR \n";
    for(i=0;i<4;i++)
        cout<<"Vendedor "<<i+1<<":\tS/ "<<var_total_vendedor[i]<<"\n";

    cout<<"\n TOTAL POR DIA \n";
    for(j=0;j<7;j++)
        cout<<"Dia "<<j+1<<":\tS/ "<<var_total_dia[j]<<"\n";

    cout<<"\nTotal acumulado de la semana:\tS/ "<<var_total_semana<<"\n";

    return 0;
}
