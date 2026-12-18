import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {5, 2, 8, 1};
        Arrays.sort(a);                                        // ascending
        System.out.println(Arrays.toString(a));
        Integer[] b = {5, 2, 8, 1};
        Arrays.sort(b, (x, y) -> y - x);                       // custom comparator: descending
        System.out.println(Arrays.toString(b));
        System.out.println("index of 5 = " + Arrays.binarySearch(a, 5));
        System.out.println("max = " + Arrays.stream(a).max().getAsInt());
    }
}
