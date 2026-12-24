import java.util.*;

class Solution {
    public boolean lemonadeChange(int[] bills) {
        List<Integer> drawer = new ArrayList<>();   // galle me saare notes

        for (int b : bills) {
            // Step 1: note galle me daalo, kitna wapas dena hai
            drawer.add(b);
            int change = b - 5;

            // Step 2: bade notes pehle dete hue change banao
            drawer.sort(Collections.reverseOrder());
            for (int i = 0; i < drawer.size() && change > 0;) {
                if (drawer.get(i) <= change) {   // ye note change me de sakte
                    change -= drawer.remove(i);
                } else {
                    i++;
                }
            }

            // Step 3: change poora nahi hua to fail
            if (change > 0) return false;
        }
        return true;
    }
}
