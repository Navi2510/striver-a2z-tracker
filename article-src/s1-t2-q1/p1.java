public class Main {
    static void pattern1(int n) {
        for (int i = 0; i < n; i++) {                             // har row (n rows)
            for (int j = 0; j < n; j++) System.out.print("* ");   // har row me n stars
            System.out.println();                                 // agli line
        }
    }

    public static void main(String[] args) {
        pattern1(5);
    }
}
