#include <bits/stdc++.h>
using namespace std;

int main() {
    int marks;

    cin >> marks;   // Step 1: marks input

    if (marks < 25)

        cout << "F\n";   // Step 2: upar se neeche ranges check (pehli jo match ho)
    else if (marks <= 44)
        cout << "E\n";
    else if (marks <= 49)
        cout << "D\n";
    else if (marks <= 59)
        cout << "C\n";
    else if (marks <= 79)
        cout << "B\n";
    else
        cout << "A\n";   // 80+ → A
    return 0;
}
