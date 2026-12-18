public class Main {
    static void f(int i, int n) {
        if (i > n) return;            // base case
        System.out.println("Hi");
        f(i + 1, n);                  // smaller problem: one print fewer
    }

    public static void main(String[] args) {
        f(1, 3);
    }
}
