class Solution {
    public String reverseWords(String s) {
        char[] a = s.toCharArray();
        int n = a.length, start = 0;
        for (int i = 0; i <= n; i++) {
            if (i == n || a[i] == ' ') {              // a word ends at i - 1
                int l = start, r = i - 1;
                while (l < r) { char t = a[l]; a[l++] = a[r]; a[r--] = t; }   // reverse in place
                start = i + 1;
            }
        }
        return new String(a);
    }
}
