class StockSpanner {
    vector<int> prices;

public:
    int next(int price) {
        prices.push_back(price);   // Step 1: aaj ka price jodo
        int span = 0;

        // Step 2: peeche chalo jab tak price <= aaj
        for (int i = (int)prices.size() - 1; i >= 0 && prices[i] <= price; i--) span++;
        return span;
    }
};
