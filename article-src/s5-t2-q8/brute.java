import java.util.*;

class Solution {
    public String reverseWords(String s) {
        String[] words = s.split(" ");
        StringBuilder ans = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            ans.append(new StringBuilder(words[i]).reverse());   // reversed copy of each word
            if (i + 1 < words.length) ans.append(' ');
        }
        return ans.toString();
    }
}
