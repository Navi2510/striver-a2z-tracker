import java.util.*;

class Solution {
    public String frequencySort(String s) {
        int[] freq = new int[128];

        for (char c : s.toCharArray()) freq[c]++;           // Step 1: har char gino
        List<List<Character>> bucket = new ArrayList<>();   // bucket[f] = jo chars f baar aaye
        for (int i = 0; i <= s.length(); i++) bucket.add(new ArrayList<>());

        // Step 2: char ko uske count wale bucket me
        for (int c = 0; c < 128; c++)
            if (freq[c] > 0) bucket.get(freq[c]).add((char) c);
        StringBuilder ans = new StringBuilder();

        for (int f = s.length(); f >= 1; f--) {   // Step 3: bada count pehle
            for (char c : bucket.get(f)) {
                for (int k = 0; k < f; k++) ans.append(c);   // char ko f baar likho
            }
        }

        return ans.toString();
    }
}
