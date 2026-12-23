public class Main {
    static void pattern7(int n) {
        for (int i = 0; i < n; i++) {                                    // row i (pyramid)
            for (int j = 0; j < n - i - 1; j++) System.out.print(" ");   // left spaces: n-i-1
            for (int j = 0; j < 2 * i + 1; j++) System.out.print("*");   // stars: 2i+1 (odd: 1, 3, 5...)
            for (int j = 0; j < n - i - 1; j++) System.out.print(" ");   // right spaces (shape symmetric)
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern7(5);
    }
}
