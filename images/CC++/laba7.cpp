#include <bitset>
#include <cstdint>
#include <iomanip>
#include <iostream>

using namespace std;

int main() {
    uint8_t nums[6];
    cout << "Введите 6 чисел в диапазоне [0..255]:\n";
    for (int i = 0; i < 6; ++i) {
        int temp;
        cin >> temp;
        if (temp < 0 || temp > 255) {
            cout << "Ошибка: число вне диапазона 8 бит!\n";
            return 1;
        }
        nums[i] = static_cast<uint8_t>(temp);
    }

    cout << left << setw(4) << "№" << setw(12) << "Исх.(dec)"
         << setw(12) << "Исх.(bin)" << setw(12) << "Изм.(dec)"
         << setw(12) << "Изм.(bin)" << setw(12) << "Сдвиг(dec)"
         << setw(12) << "Сдвиг(bin)" << "\n";

    // Индексация элементов 1..6 (как в таблице методички)
    for (int i = 0; i < 6; ++i) {
        int idx = i + 1;
        uint8_t orig = nums[i];
        uint8_t mod, shifted;

        if (idx % 2 != 0) { // Нечётный по индексу: 2-й и 4-й бит -> 1, сдвиг на 3 влево
            mod = orig | (1 << 2) | (1 << 4);
            shifted = static_cast<uint8_t>(orig << 3);
        } else {            // Чётный по индексу: 3-й и 5-й бит -> 0, сдвиг на 2 вправо
            //mod = orig & ~((1 << 3) | (1 << 5));
            
            mod = static_cast<uint8_t>(orig & ~((1u << 3) | (1u << 5)));

            shifted = static_cast<uint8_t>(orig >> 2);
        }
        cout << left << setw(4) << idx
             << setw(12) << (int)orig << setw(12) << bitset<8>(orig)
             << setw(12) << (int)mod  << setw(12) << bitset<8>(mod)
             << setw(12) << (int)shifted << setw(12) << bitset<8>(shifted) << "\n";
    }
    return 0;
}
