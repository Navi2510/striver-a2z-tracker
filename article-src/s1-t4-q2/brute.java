class Solution {
    public int reverse(int x) {
        // Step 1: sign yaad rakho
        boolean neg = x < 0;

        String s = Long.toString(Math.abs((long) x));   // Step 2: number ko string banao (bina minus)

        String r = new StringBuilder(s).reverse().toString();   // Step 3: "123" → "321"
        long val = Long.parseLong(r);
        if (neg) val = -val;   // sign wapas lagao

        // Step 4: int range ke bahar → 0
        if (val > Integer.MAX_VALUE || val < Integer.MIN_VALUE) return 0;
        return (int) val;
    }
}
