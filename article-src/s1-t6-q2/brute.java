import java.util.*;

class Solution {
    // output: [value, count] pairs, pehli baar aane ke order me
    public List<int[]> countFreq(int[] arr) {
        int n = arr.length;
        boolean[] visited = new boolean[n];   // jo already gin liye unko mark karne ke liye
        List<int[]> res = new ArrayList<>();

        // Step 1: har element ke liye
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;   // pehle gin chuke → skip
            int cnt = 1;

            // Step 2: aage ke saare same elements gino
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;   // is copy ko dobara mat gino
                    cnt++;
                }
            }

            res.add(new int[] {arr[i], cnt});   // Step 3: [value, count] save
        }

        return res;
    }
}
