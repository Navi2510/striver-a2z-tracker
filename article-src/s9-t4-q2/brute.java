import java.util.*;

class StockSpanner {
    private List<Integer> prices = new ArrayList<>();

    public int next(int price) {
        prices.add(price);   // Step 1: aaj ka price jodo
        int span = 0;
        for (int i = prices.size() - 1; i >= 0 && prices.get(i) <= price; i--) span++;   // Step 2: peeche chalo jab tak price <= aaj
        return span;
    }
}
