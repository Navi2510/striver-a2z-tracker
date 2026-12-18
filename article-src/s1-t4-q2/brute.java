class Solution {
    public int reverse(int x) {
        boolean neg = x < 0;
        String s = Long.toString(Math.abs((long) x));
        String r = new StringBuilder(s).reverse().toString();
        long val = Long.parseLong(r);                  // fits: at most 10 digits
        if (neg) val = -val;
        if (val > Integer.MAX_VALUE || val < Integer.MIN_VALUE) return 0;
        return (int) val;
    }
}
