#include <bits/stdc++.h>
using namespace std;

int main() {
    stack<int> st;
    st.push(1);
    st.push(2);
    st.push(3);
    int t = st.top();
    st.pop();
    cout << "stack top=" << t << " pop=" << t << "\n";
    queue<int> q;
    q.push(1);
    q.push(2);
    q.push(3);
    int f = q.front();
    q.pop();
    cout << "queue front=" << f << " poll=" << f << "\n";
    priority_queue<int, vector<int>, greater<int>> minH;   // min-heap
    priority_queue<int> maxH;                              // max-heap (default)
    for (int x : {4, 9, 1}) {
        minH.push(x);
        maxH.push(x);
    }
    cout << "min=" << minH.top() << " max=" << maxH.top() << "\n";
    return 0;
}
