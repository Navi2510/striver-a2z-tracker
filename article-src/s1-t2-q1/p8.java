public class Main {
    static void pattern8(int n) {
        for (int i = 0; i < n; i++) {                            // row i (ulta pyramid)
            for (int j = 0; j < i; j++) System.out.print(" ");   // left spaces: i
            // stars: 2n-(2i+1), har row 2 kam
            for (int j = 0; j < 2 * n - (2 * i + 1); j++) System.out.print("*");
            for (int j = 0; j < i; j++) System.out.print(" ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern8(5);
    }
}
