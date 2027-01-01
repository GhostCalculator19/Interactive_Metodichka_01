#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    const int N = 5, M = 4;
    double Z[N][M], B[N];
    int k = 0;                       // сколько элементов записано в B

    cout << "Введите матрицу Z(5,4) по строкам:\n";
    for (int i = 0; i < N; i++)
        for (int j = 0; j < M; j++)
            cin >> Z[i][j];

    for (int i = 0; i < N; i++) {
        double s = 0;
        int cnt = 0;
        bool neg = false;
        for (int j = 0; j < M; j++) {
            if (Z[i][j] < 0) neg = true;
            if (Z[i][j] != 0) { s += Z[i][j]; cnt++; }
        }
        if (neg) B[k++] = s / cnt;   // neg == true, значит cnt > 0
    }

    cout << "Матрица Z:\n";
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < M; j++) cout << setw(8) << Z[i][j];
        cout << endl;
    }
    cout << "Массив B:";
    if (k == 0) cout << " пуст (нет отрицательных элементов)";
    for (int i = 0; i < k; i++) cout << " " << fixed << setprecision(3) << B[i];
    cout << endl;
}