public class Main {
    static void pattern16(int n) {
        for (int i = 0; i < n; i++) {                                  // row i
            char ch = (char) ('A' + i);                                // row ka letter: A+i
            for (int j = 0; j <= i; j++) System.out.print(ch + " ");   // i+1 baar
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern16(5);
    }
}
