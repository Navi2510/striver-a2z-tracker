class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        int n = a.length;
        int[] hash = new int[n + 1];

        for (int v : a) hash[v]++;   // Step 1: har value gino
        int repeating = -1, missing = -1;
        for (int x = 1; x <= n; x++) {
            if (hash[x] == 2)

                repeating = x;   // Step 2: count 2 → repeating, 0 → missing
            else if (hash[x] == 0)
                missing = x;
        }

        return new int[] {repeating, missing};
    }
}
