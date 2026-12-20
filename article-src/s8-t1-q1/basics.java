public class Main {
    // decimal -> binary string (repeated division by 2)
    static String toBinary(int n) {
        if (n == 0) return "0";
        StringBuilder sb = new StringBuilder();
        while (n > 0) {
            sb.append(n % 2);          // remainder = next bit from the right
            n /= 2;
        }
        return sb.reverse().toString();
    }
    // binary string -> decimal (each bit times its power of 2)
    static int toDecimal(String s) {
        int num = 0, p2 = 1;
        for (int i = s.length() - 1; i >= 0; i--) {
            if (s.charAt(i) == '1') num += p2;
            p2 *= 2;
        }
        return num;
    }
    public static void main(String[] args) {
        System.out.println("13 -> " + toBinary(13));
        System.out.println("1101 -> " + toDecimal("1101"));
        int a = 13, b = 7;             // 1101, 0111
        System.out.println("a & b = " + (a & b));
        System.out.println("a | b = " + (a | b));
        System.out.println("a ^ b = " + (a ^ b));
        System.out.println("a << 1 = " + (a << 1));
        System.out.println("a >> 1 = " + (a >> 1));
        System.out.println("~a = " + (~a));
        System.out.println("-13 in 32 bits = " + Integer.toBinaryString(-13));
    }
}
