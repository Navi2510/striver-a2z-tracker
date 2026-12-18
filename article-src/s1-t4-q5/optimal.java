class Solution {
    public boolean isArmstrong(int n) {
        int k = String.valueOf(n).length();            // number of digits
        int sum = 0, dup = n;
        while (dup > 0) {
            int d = dup % 10;
            sum += (int) Math.pow(d, k);               // d^k
            dup = dup / 10;
        }
        return sum == n;
    }
}
