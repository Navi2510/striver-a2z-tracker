import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] arr = {1000000000, -5, 7, 1000000000};
        HashMap<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);
        int[] queries = {1000000000, 3, -5};
        StringBuilder sb = new StringBuilder();
        for (int q : queries) sb.append(freq.getOrDefault(q, 0)).append(" ");
        System.out.println(sb.toString().trim());
    }
}
