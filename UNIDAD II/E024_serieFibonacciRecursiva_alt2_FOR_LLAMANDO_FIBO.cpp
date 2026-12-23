#include <iostream>

using namespace std;
	int fibo(int var_n) {
    	if (var_n == 0)
    		return 0;
		else if (var_n <= 1) 
        	return var_n;
        else
    		return fibo(var_n - 1) + fibo(var_n - 2);
}
int main() {
    int var_n;

    cout << "Ingresa un numero: ";
    cin >> var_n;
    for (int i = 0; i <= var_n; i++) {
        cout << fibo(i);
        if (i < var_n) 
            cout << ", ";
    }

}