class Solution {
    public String reverseWords(String s) {
        char[] a = s.toCharArray();

        int n = a.length, start = 0;   // Step 1: word ka start
        for (int i = 0; i <= n; i++) {
            if (i == n || a[i] == ' ') {   // Step 2: space ya end → word start..i-1 poora
                int l = start, r = i - 1;

                while (l < r) {   // Step 3: us word ko two pointers se ulta
                    char t = a[l];
                    a[l++] = a[r];
                    a[r--] = t;
                }

                start = i + 1;   // agla word space ke baad
            }
        }

        return new String(a);
    }
}
