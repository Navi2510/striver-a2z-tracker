public class Main {
    static void pattern9(int n) {
        // upper half: pyramid (pattern 7)
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n - i - 1; j++) System.out.print(" ");   // spaces n-i-1
            for (int j = 0; j < 2 * i + 1; j++) System.out.print("*");   // stars 2i+1
            System.out.println();
        }

        // lower half: ulta pyramid (pattern 8)
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) System.out.print(" ");   // spaces i
            // stars 2n-(2i+1)
            for (int j = 0; j < 2 * n - (2 * i + 1); j++) System.out.print("*");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern9(5);
    }
}
