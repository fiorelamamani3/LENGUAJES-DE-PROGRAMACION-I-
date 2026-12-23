#include <iostream>
using namespace std;

int main()
{
    int i = 1, var_suma = 0,var_n= 0, var_num;
    
    cout << "ingrese la cantidad de datos : ";
    cin >> var_n;
    
    do{
        cout<<"Ingrese numero :"<<i<<endl;
        cin >> var_num;
        var_suma = var_suma + var_num;
        i=i+1;
    }while(i<=var_n);
	
	cout<< "Suma total = "<<var_suma<<endl; 
	cout<<"Promedio = "<<var_suma/var_n<<endl;
    return 0;
}

