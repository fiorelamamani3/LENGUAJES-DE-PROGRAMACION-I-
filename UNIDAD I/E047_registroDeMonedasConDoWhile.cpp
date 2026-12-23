#include <iostream>
using namespace std;

int main()
{
    double var_monto, var_saldo_total=0;
    char var_res;
    
    do{
    	cout << "ingrese el monto que desea ingresar (S/.1, S/.2, S/.5, S/.10, S/.20) : S/.";
    	cin >> var_monto;
    
    	if (var_monto != 1 && var_monto != 2 && var_monto != 5 && var_monto != 10 && var_monto != 20){
    	cout << "El valor ingresado no es correcto"<<endl;
    	break;
		}
        var_saldo_total = var_saldo_total + var_monto;
        cout << "Saldo actual : S/."<<var_saldo_total<<endl;
        
        cout << "Desea ingresar mas dinero? (S = si, N = no): "<<endl;
        cin >> var_res;
    }while(var_res == 'S' || var_res == 's');
	
	cout<< "Saldo total = "<<var_saldo_total<<endl; 
    return 0;
}
