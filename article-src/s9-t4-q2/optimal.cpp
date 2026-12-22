class StockSpanner {
    stack<pair<int, int>> st;
public:
    int next(int price) {
        int span = 1;   // Step 1: aaj ka din
        while (!st.empty() && st.top().first <= price) { span += st.top().second; st.pop(); }   // Step 2: chhote din absorb, unka span jodo
        st.push({price, span});   // Step 3: (price, span) push
        return span;
    }
};
