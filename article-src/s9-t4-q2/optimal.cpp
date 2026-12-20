class StockSpanner {
    stack<pair<int, int>> st;                          // {price, span}, prices strictly decreasing
public:
    int next(int price) {
        int span = 1;
        while (!st.empty() && st.top().first <= price) { span += st.top().second; st.pop(); }   // absorb
        st.push({price, span});
        return span;
    }
};
