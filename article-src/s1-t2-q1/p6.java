public class Main {
    static void pattern6(int n) {
        for (int i = 0; i < n; i++) {   // row i
            for (int j = 1; j <= n - i; j++) System.out.print(j + " ");   // 1 se n-i tak
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern6(5);
    }
}
