#include <iostream>
using namespace std;

int main()
{
    int var_suma = 0,var_n= 0;
    
    do{
        cout<<"Numero :"<<var_n<<endl;
        cin >> var_n;
        var_suma = var_suma + var_n;
        var_n = var_n + 1;
    } while(var_n <= 10);

    return 0;
}

//suma parcial