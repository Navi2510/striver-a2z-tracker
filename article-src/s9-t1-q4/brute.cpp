class MyQueue {
    stack<int> s1, s2;

public:
    void push(int x) {
        while (!s1.empty()) {   // Step 1: sab s2 me
            s2.push(s1.top());
            s1.pop();
        }

        s1.push(x);   // Step 2: x sabse neeche

        while (!s2.empty()) {   // Step 3: sab wapas upar → purana top pe
            s1.push(s2.top());
            s2.pop();
        }
    }

    int pop() {
        int x = s1.top();
        s1.pop();
        return x;
    }

    int peek() {
        return s1.top();
    }
    bool empty() {
        return s1.empty();
    }
};
