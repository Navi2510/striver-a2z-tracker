import java.util.*;

class Solution {
    public List<Integer> findIntersection(int[] a, int[] b) {
        int n = a.length, m = b.length;
        boolean[] vis = new boolean[m];   // b[j] already use ho gaya?
        List<Integer> res = new ArrayList<>();

        for (int i = 0; i < n; i++) {   // Step 1: a ka har element
            for (int j = 0; j < m; j++) {
                if (a[i] == b[j] && !vis[j]) {   // Step 2: b me unused match mila
                    res.add(a[i]);
                    vis[j] = true;   // is b[j] ko dobara mat use karo
                    break;
                }

                if (b[j] > a[i]) break;   // sorted: aage aur bade → match nahi
            }
        }

        return res;
    }
}
