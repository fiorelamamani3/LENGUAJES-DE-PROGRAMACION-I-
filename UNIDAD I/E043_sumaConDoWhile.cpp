#include <iostream>
using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    int i=1, var_suma = 0 ;
    do{
        cout<<"Numero :"<<i<<endl;
        var_suma = i + 1;
        i=i+1;
    }while(i<=10);
    
    cout << "La suma total es : " << var_suma ;

    return 0;
}