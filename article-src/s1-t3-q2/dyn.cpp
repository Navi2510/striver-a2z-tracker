#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> v;
    v.push_back(3);
    v.push_back(1);
    v.push_back(2);
    v[0] = 10;
    v.pop_back();
    cout << "[" << v[0] << ", " << v[1] << "] size=" << v.size() << "\n";
    sort(v.begin(), v.end());
    cout << "[" << v[0] << ", " << v[1] << "]\n";
    pair<int, int> p = {5, 7};
    cout << p.first << " " << p.second << "\n";
    return 0;
}
