class Solution {
    public int countDigits(int n) {
        return (int) (Math.log10(n) + 1);    // digits = floor(log10 n) + 1
    }
}
