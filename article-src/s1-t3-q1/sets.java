import java.util.*;

public class Main {
    public static void main(String[] args) {
        TreeSet<Integer> ts = new TreeSet<>(List.of(5, 1, 3, 1));   // sorted, unique
        System.out.println(ts + " contains 3? " + ts.contains(3));
        System.out.println("ceiling(2)=" + ts.ceiling(2) + " first=" + ts.first());
        HashSet<Integer> hs = new HashSet<>(List.of(5, 1, 3, 1));   // unique, no order
        System.out.println("hash size=" + hs.size());
    }
}
