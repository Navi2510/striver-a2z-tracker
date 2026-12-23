import java.util.*;

class Solution {
    public String reverseWords(String s) {
        List<String> words = new ArrayList<>();
        StringBuilder cur = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == ' ') {   // Step 1: space → current word khatam (khaali ho to ignore)
                if (cur.length() > 0) {
                    words.add(cur.toString());
                    cur.setLength(0);
                }
            } else cur.append(c);   // letter → word me jodo
        }

        if (cur.length() > 0) words.add(cur.toString());   // last word
        StringBuilder ans = new StringBuilder();

        for (int i = words.size() - 1; i >= 0; i--) {   // Step 2: last se pehle tak join
            ans.append(words.get(i));
            if (i > 0) ans.append(' ');   // beech me ek space
        }

        return ans.toString();
    }
}
