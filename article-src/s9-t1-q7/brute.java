import java.util.*;

class Solution {
    public boolean isValid(String s) {
        String prev = null;
        while (!s.equals(prev)) {   // Step 1: jab tak kuch badle
            prev = s;
            s = s.replace("()", "").replace("[]", "").replace("{}", "");   // bagal wale pairs hatao
        }
        return s.isEmpty();   // Step 2: sab hat gaya → valid
    }
}
