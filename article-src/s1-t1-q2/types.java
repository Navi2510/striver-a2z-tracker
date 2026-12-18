public class Main {
    public static void main(String[] args) {
        int a = 100000, b = 100000;
        long wrong = a * b;          // multiplied as int, overflows first
        long right = (long) a * b;   // cast first, then multiply
        System.out.println("wrong = " + wrong);
        System.out.println("right = " + right);
    }
}
