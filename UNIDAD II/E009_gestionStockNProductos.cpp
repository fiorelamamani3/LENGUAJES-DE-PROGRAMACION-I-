#include <iostream>
using namespace std;

int main() {
    int var_n, i, var_limite, var_total=0, var_bajo_limite=0;
    int var_stock[20], var_mayor, var_menor, var_pos_mayor=0, var_pos_menor=0;

    do {
    	cout << "GESTION DEL STOCK DE UN CONJUNTO DE N PRODUCTOS (N ingresado por el usuario, entre 1 y 20)" << endl;
        cout<<"Ingrese la cantidad de productos (1-20): ";
        cin>>var_n;
        if(var_n<1 || var_n>20)
            cout<<"Error: N debe estar entre 1 y 20.\n";
    } while(var_n<1 || var_n>20);

    cout<<"\n";

    for(i=0;i<var_n;i++) {
        do {
            cout<<"Unidades del producto "<<i+1<<": ";
            cin>>var_stock[i];
            if(var_stock[i]<0)
                cout<<"Error: las unidades no pueden ser negativas.\n";
        } while(var_stock[i]<0);
    }

    do {
        cout<<"\nIngrese el limite minimo de stock (L): "; cin >> var_limite;
        if(var_limite<0)
            cout<<"Error: el limite no puede ser negativo.\n";
    } while(var_limite<0);

    var_mayor=var_stock[0];
    var_menor=var_stock[0];

    for(i=0;i<var_n;i++) {
        var_total+=var_stock[i];

        if(var_stock[i]>var_mayor) {
            var_mayor=var_stock[i];
            var_pos_mayor=i;
        }

        if(var_stock[i]<var_menor) {
            var_menor=var_stock[i];
            var_pos_menor=i;
        }

        if(var_stock[i]<var_limite)
            var_bajo_limite++;
    }

    cout<<"\n--- REPORTE DE INVENTARIO ---\n";
    cout<<"Total en existencia:\t"<<var_total<<" unidades\n";
    cout<<"Mayor stock:\t\tProducto "<<var_pos_mayor+1<<" (indice "<<var_pos_mayor+1<<") con "<<var_mayor<<" unidades\n";
    cout<<"Menor stock:\t\tProducto "<<var_pos_menor+1<<" (indice "<<var_pos_menor+1<<") con "<<var_menor<<" unidades\n";
    cout<<"Productos bajo L="<<var_limite<<":\t"<<var_bajo_limite<<"\n";

    if(var_bajo_limite>0)
        cout<<"\nALERTA: hay "<<var_bajo_limite<<" producto(s) que requieren reabastecimiento.\n";
    else
        cout<<"\nTodos los productos cumplen con el stock minimo.\n";

    return 0;
}
