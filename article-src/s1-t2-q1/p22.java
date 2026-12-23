public class Main {
    static void pattern22(int n) {
        for (int i = 0; i < 2 * n - 1; i++) {   // (2n-1) x (2n-1) grid
            for (int j = 0; j < 2 * n - 1; j++) {
                // char diwaaron se doori
                int top = i, left = j, right = (2 * n - 2) - j, down = (2 * n - 2) - i;
                // value = n - (sabse paas wali diwaar ki doori)
                System.out.print(n - Math.min(Math.min(top, down), Math.min(left, right)) + " ");
            }

            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern22(5);
    }
}
