class MyStack {
    queue<int> q1, q2;

public:
    void push(int x) {
        q2.push(x);   // Step 1: naya q2 me pehle

        while (!q1.empty()) {   // Step 2: purane sab uske peeche
            q2.push(q1.front());
            q1.pop();
        }

        swap(q1, q2);   // Step 3: swap → q1 ke front pe naya
    }

    int pop() {
        int x = q1.front();
        q1.pop();
        return x;
    }

    int top() {
        return q1.front();
    }
    bool empty() {
        return q1.empty();
    }
};
