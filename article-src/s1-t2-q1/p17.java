public class Main {
    static void pattern17(int n) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n - i - 1; j++) System.out.print(" ");   // left spaces
            char ch = 'A';                                               // har row A se
            int breakpoint = (2 * i + 1) / 2;                            // beech tak letter badhao, phir ghatao
            for (int j = 1; j <= 2 * i + 1; j++) {
                System.out.print(ch);
                if (j <= breakpoint)
                    ch++;   // A B C ...
                else
                    ch--;   // ... C B A
            }

            for (int j = 0; j < n - i - 1; j++) System.out.print(" ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern17(5);
    }
}
