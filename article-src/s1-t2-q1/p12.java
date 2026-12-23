public class Main {
    static void pattern12(int n) {
        int space = 2 * (n - 1);   // pehli row me beech ke spaces 2(n-1)
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) System.out.print(j);         // left: 1..i
            for (int j = 1; j <= space; j++) System.out.print(" ");   // beech ke spaces
            for (int j = i; j >= 1; j--) System.out.print(j);         // right: i..1
            System.out.println();
            space -= 2;   // har row 2 spaces kam
        }
    }

    public static void main(String[] args) {
        pattern12(5);
    }
}
