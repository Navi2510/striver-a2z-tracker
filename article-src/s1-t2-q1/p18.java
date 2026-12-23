public class Main {
    static void pattern18(int n) {
        for (int i = 0; i < n; i++) {   // row i
            // last letter se i peeche se shuru, last tak
            for (char ch = (char) ('A' + n - 1 - i); ch <= 'A' + n - 1; ch++) System.out.print(ch + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern18(5);
    }
}
