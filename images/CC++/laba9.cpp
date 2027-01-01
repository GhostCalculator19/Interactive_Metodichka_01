#include <iostream>
#include <cmath>
using namespace std;

// Пример реализации для Варианта 1
int main() {
    double a = -3.0, b = 0.0, h = 0.1;
    double x = a, y;

    cout.width(12); cout << "x";
    cout << " | ";
    cout.width(15); cout << "y" << "\n";
    cout << "------------------------------\n";

    while (x <= b + h / 2.0) {
        if (x > -1.0 + 1e-9) {
            y = 1.0 / ((x + 1.0) * sqrt(x * x + 1.0));
        } else {
            double ln_x = log(fabs(x));
            y = -(pow(ln_x, 3) + 1.5 * pow(ln_x, 2) + 1.5 * ln_x + 0.75) / (2.0 * x * x);
        }

        cout.precision(4);
        cout << fixed;
        cout.width(12); cout << x;
        cout << " | ";
        cout.width(15); cout << y << "\n";

        x += h;
    }

    return 0;
}