public class Main {
    static void pattern20(int n) {
        int spaces = 2 * n - 2;   // beech ke spaces shuru me 2n-2
        for (int i = 1; i <= 2 * n - 1; i++) {
            int stars = (i > n) ? 2 * n - i : i;   // upper half badhte, lower ghatte
            for (int j = 1; j <= stars; j++) System.out.print("*");
            for (int j = 1; j <= spaces; j++) System.out.print(" ");   // beech ke spaces
            for (int j = 1; j <= stars; j++) System.out.print("*");
            System.out.println();
            if (i < n)
                spaces -= 2;   // upar: spaces kam
            else
                spaces += 2;   // neeche: spaces zyada
        }
    }

    public static void main(String[] args) {
        pattern20(5);
    }
}
