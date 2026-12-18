public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 3, 2, 1, 3};
        int[] hash = new int[13];          // values are at most 12
        for (int x : arr) hash[x]++;       // pre-compute
        int[] queries = {1, 4, 2, 3, 12};
        StringBuilder sb = new StringBuilder();
        for (int q : queries) sb.append(hash[q]).append(" ");   // fetch in O(1)
        System.out.println(sb.toString().trim());
    }
}
