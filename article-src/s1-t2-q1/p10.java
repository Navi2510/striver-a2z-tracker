public class Main {
    static void pattern10(int n) {
        for (int i = 1; i <= 2 * n - 1; i++) {                         // total 2n-1 rows
            int stars = (i <= n) ? i : 2 * n - i;                      // i <= n → i stars (badhte), warna 2n-i (ghatte)
            for (int j = 1; j <= stars; j++) System.out.print("* ");   // utne stars
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern10(5);
    }
}
