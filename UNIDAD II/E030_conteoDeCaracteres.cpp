#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    string var_texto;
    cout << "Escriba una frase:";
    getline(cin,var_texto);
    int var_vocales=0, var_consonantes=0,var_digitos=0, var_espacios=0;
    for(char var_c : var_texto){
        char var_m = tolower(var_c);
        if(isalpha(var_c)){
            if(var_m == 'a' || var_m == 'e' || var_m == 'i' || var_m == 'o' || var_m == 'u')
                var_vocales++;
            else
                var_consonantes++;
        }else if (isdigit(var_c)){
        	var_digitos++;
		}else if (isspace(var_c)){
			var_espacios++;
		}
    }
    cout << "Vocales: " << var_vocales << endl;
    cout << "Consonantes: " << var_consonantes << endl;
    cout << "Digitos: " << var_digitos << endl;
    cout << "espacios: " << var_espacios << endl;
    return 0;
}