import java.util.*;

class Solution {
    public String frequencySort(String s) {
        Map<Character, Integer> freq = new HashMap<>();
        for (char c : s.toCharArray()) freq.put(c, freq.getOrDefault(c, 0) + 1);
        List<Character> chars = new ArrayList<>(freq.keySet());
        chars.sort((a, b) -> freq.get(b) - freq.get(a));   // most frequent first
        StringBuilder ans = new StringBuilder();
        for (char c : chars) {
            for (int k = 0; k < freq.get(c); k++) ans.append(c);   // write c freq times
        }
        return ans.toString();
    }
}
