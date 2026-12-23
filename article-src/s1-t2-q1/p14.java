public class Main {
    static void pattern14(int n) {
        for (int i = 0; i < n; i++) {   // row i
            // A se A+i tak
            for (char ch = 'A'; ch <= 'A' + i; ch++) System.out.print(ch + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        pattern14(5);
    }
}
