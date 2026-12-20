class MyQueue {
    stack<int> s1, s2;
public:
    void push(int x) {
        while (!s1.empty()) { s2.push(s1.top()); s1.pop(); }   // move everything out
        s1.push(x);                                            // x goes to the bottom
        while (!s2.empty()) { s1.push(s2.top()); s2.pop(); }   // put everything back on top
    }
    int pop() { int x = s1.top(); s1.pop(); return x; }       // oldest is on top of s1
    int peek() { return s1.top(); }
    bool empty() { return s1.empty(); }
};
