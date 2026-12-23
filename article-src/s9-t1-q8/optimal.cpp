class MinStack {
    stack<long long> st;
    long long mini;   // current minimum
public:
    void push(int val) {
        long long v = val;
        if (st.empty()) {   // push: pehla element
            st.push(v);
            mini = v;
        } else if (v >= mini)
            st.push(v);   // normal value
        else {
            st.push(2 * v - mini);   // naya min → encoded (2v - min) push
            mini = v;
        }
    }

    void pop() {
        long long x = st.top();
        st.pop();
        if (x < mini) mini = 2 * mini - x;   // pop: encoded tha → purana min wapas
    }

    int top() {
        long long x = st.top();
        return (int)(x < mini ? mini : x);   // top: encoded → asli value = mini
    }

    int getMin() {
        return (int)mini;
    }
};
