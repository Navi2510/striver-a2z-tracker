class MyStack {
    queue<int> q1, q2;
public:
    void push(int x) {
        q2.push(x);                                // newest goes first in q2
        while (!q1.empty()) { q2.push(q1.front()); q1.pop(); }   // then all the older ones
        swap(q1, q2);                              // q1 now has the newest at its front
    }
    int pop() { int x = q1.front(); q1.pop(); return x; }
    int top() { return q1.front(); }
    bool empty() { return q1.empty(); }
};
