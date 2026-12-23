import java.util.*;

class StockSpanner {
    private Stack<int[]> st = new Stack<>();

    public int next(int price) {
        int span = 1;   // Step 1: aaj ka din

        // Step 2: chhote din absorb, unka span jodo
        while (!st.isEmpty() && st.peek()[0] <= price) span += st.pop()[1];

        st.push(new int[] {price, span});   // Step 3: (price, span) push
        return span;
    }
}
