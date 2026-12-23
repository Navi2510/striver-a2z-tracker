import java.util.*;

class Solution {
    public String frequencySort(String s) {
        Map<Character, Integer> freq = new HashMap<>();

        // Step 1: har char gino
        for (char c : s.toCharArray()) freq.put(c, freq.getOrDefault(c, 0) + 1);
        List<Character> chars = new ArrayList<>(freq.keySet());

        chars.sort((a, b) -> freq.get(b) - freq.get(a));   // Step 2: zyada count wala pehle
        StringBuilder ans = new StringBuilder();
        for (char c : chars) {
            for (int k = 0; k < freq.get(c); k++) ans.append(c);   // Step 3: har char ko count baar likho
        }

        return ans.toString();
    }
}
