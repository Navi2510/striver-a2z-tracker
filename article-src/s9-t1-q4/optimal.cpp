class MyQueue {
    stack<int> in, out;
    void shift() {
        if (out.empty())                           // refill only when out is empty
            while (!in.empty()) { out.push(in.top()); in.pop(); }
    }
public:
    void push(int x) { in.push(x); }               // O(1)
    int pop() { shift(); int x = out.top(); out.pop(); return x; }
    int peek() { shift(); return out.top(); }
    bool empty() { return in.empty() && out.empty(); }
};
