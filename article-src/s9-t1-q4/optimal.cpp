class MyQueue {
    stack<int> in, out;
    void shift() {
        if (out.empty())   // shift: out khaali ho tabhi
            while (!in.empty()) { out.push(in.top()); in.pop(); }   // in ko out me udelo → order ulta → purana upar
    }
public:
    void push(int x) { in.push(x); }   // push: bas in me, O(1)
    int pop() { shift(); int x = out.top(); out.pop(); return x; }
    int peek() { shift(); return out.top(); }   // pop/peek se pehle shift
    bool empty() { return in.empty() && out.empty(); }
};
