class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        int n = a.length;
        int[] hash = new int[n + 1];
        for (int v : a) hash[v]++;                        // count each value
        int repeating = -1, missing = -1;
        for (int x = 1; x <= n; x++) {
            if (hash[x] == 2) repeating = x;
            else if (hash[x] == 0) missing = x;
        }
        return new int[]{repeating, missing};
    }
}
