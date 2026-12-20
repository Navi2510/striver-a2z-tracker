import java.util.*;

class Solution {
    public boolean isValid(String s) {
        String prev = null;
        while (!s.equals(prev)) {                  // repeat until nothing changes
            prev = s;
            s = s.replace("()", "").replace("[]", "").replace("{}", "");   // delete adjacent pairs
        }
        return s.isEmpty();
    }
}
