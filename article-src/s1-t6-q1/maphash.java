import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] arr = {1000000000, -5, 7, 1000000000};
        HashMap<Integer, Integer> freq = new HashMap<>();   // bade/negative numbers → array nahi, map

        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);   // Step 1: precompute counts
        int[] queries = {1000000000, 3, -5};
        StringBuilder sb = new StringBuilder();

        // Step 2: query: nahi hai to 0
        for (int q : queries) sb.append(freq.getOrDefault(q, 0)).append(" ");
        System.out.println(sb.toString().trim());
    }
}
