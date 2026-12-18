public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) System.out.print(i + " ");
        System.out.println();
        for (int i = 5; i >= 1; i--) System.out.print(i + " ");
        System.out.println();
        for (int i = 1; i <= 3; i++) {          // rows
            for (int j = 1; j <= i; j++) {      // stars in row i
                System.out.print("* ");
            }
            System.out.println();
        }
    }
}
