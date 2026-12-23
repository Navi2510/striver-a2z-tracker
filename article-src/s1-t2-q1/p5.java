public class Main {
    static void pattern5(int n) {
        for (int i = 0; i < n; i++) {                                 // row i
            for (int j = 0; j < n - i; j++) System.out.print("* ");   // stars n se ghatte: n - i
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern5(5);
    }
}
