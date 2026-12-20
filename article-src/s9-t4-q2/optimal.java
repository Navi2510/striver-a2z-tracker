import java.util.*;

class StockSpanner {
    private Stack<int[]> st = new Stack<>();           // {price, span}, prices strictly decreasing

    public int next(int price) {
        int span = 1;
        while (!st.isEmpty() && st.peek()[0] <= price) span += st.pop()[1];   // absorb smaller days
        st.push(new int[]{price, span});
        return span;
    }
}
