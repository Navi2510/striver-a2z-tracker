import java.util.*;

class Solution {
    public String frequencySort(String s) {
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        List<List<Character>> bucket = new ArrayList<>();   // bucket[f] = chars seen f times
        for (int i = 0; i <= s.length(); i++) bucket.add(new ArrayList<>());
        for (int c = 0; c < 128; c++) if (freq[c] > 0) bucket.get(freq[c]).add((char) c);
        StringBuilder ans = new StringBuilder();
        for (int f = s.length(); f >= 1; f--) {       // biggest frequency first
            for (char c : bucket.get(f)) {
                for (int k = 0; k < f; k++) ans.append(c);
            }
        }
        return ans.toString();
    }
}
