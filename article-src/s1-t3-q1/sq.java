import java.util.*;

public class Main {
    public static void main(String[] args) {
        Deque<Integer> st = new ArrayDeque<>();   // stack: push/pop/peek
        st.push(1);
        st.push(2);
        st.push(3);
        System.out.println("stack top=" + st.peek() + " pop=" + st.pop());
        Queue<Integer> q = new ArrayDeque<>();   // queue: offer/poll/peek
        q.offer(1);
        q.offer(2);
        q.offer(3);
        System.out.println("queue front=" + q.peek() + " poll=" + q.poll());
        PriorityQueue<Integer> minH = new PriorityQueue<>();   // min-heap
        // max-heap
        PriorityQueue<Integer> maxH = new PriorityQueue<>(Collections.reverseOrder());
        for (int x : new int[] {4, 9, 1}) {
            minH.add(x);
            maxH.add(x);
        }
        System.out.println("min=" + minH.peek() + " max=" + maxH.peek());
    }
}
