public class Main {
    static void pattern19(int n) {
        int iniS = 0;   // upper half: beech ke spaces 0 se
        for (int i = 0; i < n; i++) {
            for (int j = 1; j <= n - i; j++) System.out.print("*");   // left stars n-i
            for (int j = 0; j < iniS; j++) System.out.print(" ");     // beech ke spaces
            for (int j = 1; j <= n - i; j++) System.out.print("*");
            iniS += 2;   // har row 2 spaces zyada
            System.out.println();
        }

        iniS = 2 * n - 2;   // lower half: spaces 2n-2 se
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) System.out.print("*");
            for (int j = 0; j < iniS; j++) System.out.print(" ");
            for (int j = 1; j <= i; j++) System.out.print("*");
            iniS -= 2;   // har row 2 kam
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern19(5);
    }
}
