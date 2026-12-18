#include <bits/stdc++.h>
using namespace std;

void byValue(int num) {
    num += 5;                     // changes only the copy
}

void changeArray(vector<int>& arr) {   // & = pass by reference
    arr[0] = 99;
}

int main() {
    int num = 10;
    byValue(num);
    cout << "after byValue: " << num << "\n";

    vector<int> arr = {1, 2, 3};
    changeArray(arr);
    cout << "after array change: " << arr[0] << "\n";
    return 0;
}
