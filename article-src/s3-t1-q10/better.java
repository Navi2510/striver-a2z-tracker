class Solution {
    public int missingNumber(int[] a, int N) {
        int[] hash = new int[N + 1];   // hash[x] = 1 matlab x present
        for (int v : a) {
            hash[v] = 1;   // Step 1: jo hai unko mark
        }

        for (int x = 1; x <= N; x++) {
            if (hash[x] == 0) return x;   // Step 2: khaali slot = missing
        }

        return -1;
    }
}
