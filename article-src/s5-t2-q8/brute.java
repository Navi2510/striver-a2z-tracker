import java.util.*;

class Solution {
    public String reverseWords(String s) {
        String[] words = s.split(" ");   // Step 1: words me todo
        StringBuilder ans = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            ans.append(new StringBuilder(words[i]).reverse());   // Step 2: har word ulta karke jodo
            if (i + 1 < words.length) ans.append(' ');           // beech me space
        }

        return ans.toString();
    }
}
