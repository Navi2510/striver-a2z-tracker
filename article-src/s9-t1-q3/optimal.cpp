class MyStack {
    queue<int> q;

public:
    void push(int x) {
        q.push(x);   // Step 1: x peeche

        for (int i = 0; i < (int)q.size() - 1; i++) {   // Step 2: baaki sab rotate → x front pe
            q.push(q.front());
            q.pop();
        }
    }

    int pop() {
        int x = q.front();
        q.pop();
        return x;
    }

    int top() {
        return q.front();
    }
    bool empty() {
        return q.empty();
    }
};
