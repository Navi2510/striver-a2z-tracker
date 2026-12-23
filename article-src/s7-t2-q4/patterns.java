import java.util.*;

public class Main {
    static int[] arr = {1, 2, 1};
    static int k = 2;

    // Pattern 1: print ALL subsequences with sum k
    static void printAll(int i, List<Integer> cur, int sum) {
        if (i == arr.length) {
            if (sum == k) System.out.println(cur);
            return;
        }

        cur.add(arr[i]);
        printAll(i + 1, cur, sum + arr[i]);   // pick
        cur.remove(cur.size() - 1);
        printAll(i + 1, cur, sum);   // not pick
    }

    // Pattern 2: print only ONE -> return true to stop the other calls
    static boolean printOne(int i, List<Integer> cur, int sum) {
        if (i == arr.length) {
            if (sum == k) {
                System.out.println(cur);
                return true;
            }

            return false;
        }

        cur.add(arr[i]);
        if (printOne(i + 1, cur, sum + arr[i])) return true;   // found -> don't explore more
        cur.remove(cur.size() - 1);
        return printOne(i + 1, cur, sum);
    }

    // Pattern 3: COUNT -> base case returns 1/0, add the two branches
    static int count(int i, int sum) {
        if (i == arr.length) return sum == k ? 1 : 0;
        return count(i + 1, sum + arr[i]) + count(i + 1, sum);
    }

    public static void main(String[] args) {
        System.out.println("all:");
        printAll(0, new ArrayList<>(), 0);
        System.out.println("one:");
        printOne(0, new ArrayList<>(), 0);
        System.out.println("count: " + count(0, 0));
    }
}
