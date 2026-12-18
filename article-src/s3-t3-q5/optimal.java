import java.util.HashMap;

class Solution {
    public int maxLen(int[] arr) {
        HashMap<Integer, Integer> first = new HashMap<>();   // prefix sum -> first index
        int sum = 0, maxi = 0;
        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
            if (sum == 0) maxi = i + 1;                   // whole prefix sums to 0
            else if (first.containsKey(sum)) {            // same prefix seen before
                maxi = Math.max(maxi, i - first.get(sum));
            } else {
                first.put(sum, i);
            }
        }
        return maxi;
    }
}
