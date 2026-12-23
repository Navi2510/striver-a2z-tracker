#include <bits/stdc++.h>
using namespace std;

int main() {
    int day;

    cin >> day;   // Step 1: day number input

    switch (day) {   // Step 2: number ke hisaab se case
        case 1:
            cout << "Monday\n";
            break;   // break na ho to agla case bhi chal jaata
        case 2:
            cout << "Tuesday\n";
            break;
        case 3:
            cout << "Wednesday\n";
            break;
        case 4:
            cout << "Thursday\n";
            break;
        case 5:
            cout << "Friday\n";
            break;
        case 6:
            cout << "Saturday\n";
            break;
        case 7:
            cout << "Sunday\n";
            break;
        default:
            cout << "Invalid\n";   // 1-7 ke bahar → Invalid
    }

    return 0;
}
