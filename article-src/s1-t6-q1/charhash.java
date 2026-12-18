public class Main {
    public static void main(String[] args) {
        String s = "abcdabefc";
        int[] hash = new int[26];
        for (char c : s.toCharArray()) hash[c - 'a']++;
        char[] queries = {'a', 'c', 'z'};
        StringBuilder sb = new StringBuilder();
        for (char q : queries) sb.append(hash[q - 'a']).append(" ");
        System.out.println(sb.toString().trim());
    }
}
