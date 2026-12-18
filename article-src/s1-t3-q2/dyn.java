import java.util.*;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> v = new ArrayList<>();
        v.add(3); v.add(1); v.add(2);          // push_back
        v.set(0, 10);                          // v[0] = 10
        v.remove(v.size() - 1);                // pop_back
        System.out.println(v + " size=" + v.size());
        Collections.sort(v);
        System.out.println(v);
        int[] p = {5, 7};                      // a "pair" (or a small class / record)
        System.out.println(p[0] + " " + p[1]);
    }
}
