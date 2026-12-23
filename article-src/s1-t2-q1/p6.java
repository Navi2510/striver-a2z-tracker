public class Main {
    static void pattern6(int n) {
        for (int i = 0; i < n; i++) {   // row i
            // 1 se n-i tak
            for (int j = 1; j <= n - i; j++) System.out.print(j + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern6(5);
    }
}
