public class Main {
    public static void main(String[] args) {
        String s = "abcdabefc";

        int[] hash = new int[26];                         // Step 1: 26 letters ka count array
        for (char c : s.toCharArray()) hash[c - 'a']++;   // precompute: har char ka count (a → 0)
        char[] queries = {'a', 'c', 'z'};
        StringBuilder sb = new StringBuilder();

        for (char q : queries) sb.append(hash[q - 'a']).append(" ");   // Step 2: har query O(1) me
        System.out.println(sb.toString().trim());
    }
}
