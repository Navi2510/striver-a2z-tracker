public class Main {
    static void pattern13(int n) {
        int num = 1;   // chalta counter, rows ke paar bhi badhta
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {   // row i me i numbers
                System.out.print(num + " ");
                num++;   // agla number
            }

            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern13(5);
    }
}
