public class Main {
    static void pattern15(int n) {
        for (int i = 0; i < n; i++) {   // row i
            // A se A+(n-i-1) tak (ghatta)
            for (char ch = 'A'; ch <= 'A' + (n - i - 1); ch++) System.out.print(ch + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern15(5);
    }
}
