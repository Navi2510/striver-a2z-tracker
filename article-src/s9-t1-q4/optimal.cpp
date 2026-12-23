class MyQueue {
    stack<int> in, out;
    void shift() {
        if (out.empty())            // shift: out khaali ho tabhi
            while (!in.empty()) {   // in ko out me udelo → order ulta → purana upar
                out.push(in.top());
                in.pop();
            }
    }

public:
    void push(int x) {
        in.push(x);
    }   // push: bas in me, O(1)
    int pop() {
        shift();
        int x = out.top();
        out.pop();
        return x;
    }

    int peek() {   // pop/peek se pehle shift
        shift();
        return out.top();
    }

    bool empty() {
        return in.empty() && out.empty();
    }
};
