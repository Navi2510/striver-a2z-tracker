import java.util.HashMap;

class Solution {
    public int maxLen(int[] arr) {
        HashMap<Integer, Integer> first = new HashMap<>();   // prefix sum → pehla index
        int sum = 0, maxi = 0;
        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];   // Step 1: prefix sum
            if (sum == 0)
                maxi = i + 1;   // shuru se yahan tak 0

            else if (first.containsKey(sum)) {               // Step 2: same prefix pehle mila → beech ka sum 0
                maxi = Math.max(maxi, i - first.get(sum));   // length = i - pehla index (5 - 0)
            } else {
                first.put(sum, i);   // Step 3: pehli baar → index save
            }
        }

        return maxi;
    }
}
