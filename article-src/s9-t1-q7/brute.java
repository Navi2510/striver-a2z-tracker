import java.util.*;

class Solution {
    public boolean isValid(String s) {
        String prev = null;

        while (!s.equals(prev)) {   // Step 1: jab tak kuch badle
            prev = s;
            // bagal wale pairs hatao
            s = s.replace("()", "").replace("[]", "").replace("{}", "");
        }

        return s.isEmpty();   // Step 2: sab hat gaya → valid
    }
}
