#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    char var_saludo[5]={'H','o','l','a','\0'};
    char var_saludo2[]="Hola";
    cout << var_saludo << endl;
    cout << var_saludo2<< endl;
    cout << "Tamanio en memoria" << sizeof(var_saludo2) << endl;

    for(int i=0; var_saludo2[i]!='\0'; i++)
        cout << "Casilla " << i << " : " << var_saludo2[i]<<endl;

    return 0;
}