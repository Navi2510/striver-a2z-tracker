class MinStack {
    stack<long long> st;
    long long mini;                                // current minimum
public:
    void push(int val) {
        long long v = val;
        if (st.empty()) { st.push(v); mini = v; }
        else if (v >= mini) st.push(v);            // normal value
        else {
            st.push(2 * v - mini);                 // encoded: smaller than the new min
            mini = v;
        }
    }
    void pop() {
        long long x = st.top(); st.pop();
        if (x < mini) mini = 2 * mini - x;         // encoded -> restore the previous min
    }
    int top() {
        long long x = st.top();
        return (int)(x < mini ? mini : x);         // encoded top means the real value is mini
    }
    int getMin() { return (int)mini; }
};
