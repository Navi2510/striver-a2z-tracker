import java.util.*;

public class Main {
    public static void main(String[] args) {
        String s = "banana";
        TreeMap<Character, Integer> freq = new TreeMap<>();     // sorted by key
        for (char c : s.toCharArray()) freq.put(c, freq.getOrDefault(c, 0) + 1);
        System.out.println(freq);
        HashMap<String, Integer> age = new HashMap<>();         // O(1) average
        age.put("ram", 20);
        System.out.println(age.get("ram") + " " + age.containsKey("shyam"));
    }
}
