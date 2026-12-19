import java.util.*;

class Solution {
    public String reverseWords(String s) {
        List<String> words = new ArrayList<>();
        StringBuilder cur = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == ' ') {
                if (cur.length() > 0) { words.add(cur.toString()); cur.setLength(0); }
            } else cur.append(c);
        }
        if (cur.length() > 0) words.add(cur.toString());
        StringBuilder ans = new StringBuilder();
        for (int i = words.size() - 1; i >= 0; i--) {   // words from last to first
            ans.append(words.get(i));
            if (i > 0) ans.append(' ');
        }
        return ans.toString();
    }
}
