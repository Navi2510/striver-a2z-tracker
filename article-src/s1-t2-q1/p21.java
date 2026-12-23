public class Main {
    static void pattern21(int n) {
        for (int i = 0; i < n; i++) {   // har cell (i, j)
            for (int j = 0; j < n; j++) {
                // border → star, andar → space
                if (i == 0 || j == 0 || i == n - 1 || j == n - 1)
                    System.out.print("*");
                else
                    System.out.print(" ");
            }

            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern21(5);
    }
}
