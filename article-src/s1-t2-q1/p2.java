public class Main {
    static void pattern2(int n) {
        for (int i = 0; i < n; i++) {                              // row i
            for (int j = 0; j <= i; j++) System.out.print("* ");   // row i me i+1 stars
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern2(5);
    }
}
