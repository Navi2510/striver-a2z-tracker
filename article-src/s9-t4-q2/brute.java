import java.util.*;

class StockSpanner {
    private List<Integer> prices = new ArrayList<>();

    public int next(int price) {
        prices.add(price);   // Step 1: aaj ka price jodo
        int span = 0;

        // Step 2: peeche chalo jab tak price <= aaj
        for (int i = prices.size() - 1; i >= 0 && prices.get(i) <= price; i--) span++;
        return span;
    }
}
