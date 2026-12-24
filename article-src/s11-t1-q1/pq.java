import java.util.*;

class Main {
    public static void main(String[] args) {
        // Step 1: min-heap (Java ka default)
        PriorityQueue<Integer> minPq = new PriorityQueue<>();
        for (int x : new int[] {5, 1, 8, 3, 2}) minPq.add(x);   // har add O(log n)
        System.out.println("min top: " + minPq.peek());         // peek O(1)

        // Step 2: poll karte jao → sorted order me nikalta
        StringBuilder sb = new StringBuilder();
        while (!minPq.isEmpty()) sb.append(minPq.poll()).append(' ');
        System.out.println("min order: " + sb.toString().trim());

        // Step 3: max-heap → reverseOrder
        PriorityQueue<Integer> maxPq = new PriorityQueue<>(Collections.reverseOrder());
        for (int x : new int[] {5, 1, 8, 3, 2}) maxPq.add(x);
        System.out.println("max top: " + maxPq.peek());

        // Step 4: array index rules (0-based)
        int i = 1;
        System.out.println("parent of 1: " + (i - 1) / 2 + ", children of 1: " + (2 * i + 1) + " " + (2 * i + 2));
    }
}
