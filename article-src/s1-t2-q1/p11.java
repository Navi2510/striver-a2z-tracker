public class Main {
    static void pattern11(int n) {
        for (int i = 0; i < n; i++) {           // row i
            int start = (i % 2 == 0) ? 1 : 0;   // even row 1 se, odd row 0 se shuru
            for (int j = 0; j <= i; j++) {
                System.out.print(start + " ");
                start = 1 - start;   // har baar 1 ↔ 0 flip
            }

            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern11(5);
    }
}
