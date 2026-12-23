public class Main {
    static void pattern3(int n) {
        for (int i = 1; i <= n; i++) {                                // row i
            for (int j = 1; j <= i; j++) System.out.print(j + " ");   // 1 se i tak numbers
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern3(5);
    }
}
