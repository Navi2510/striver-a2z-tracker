public class Main {
    public static void main(String[] args) {
        int n = 7789, cnt = 0;
        while (n > 0) {
            cnt++;
            n = n / 10;        // drop the last digit
        }
        System.out.println("digits = " + cnt);

        int x = 100;
        do {
            System.out.println("do-while ran once");
        } while (x < 10);      // false, but the body already ran
    }
}
