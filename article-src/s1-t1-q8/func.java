public class Main {
    static void byValue(int num) {
        num += 5;                 // changes only the copy
    }

    static void changeArray(int[] arr) {
        arr[0] = 99;              // same array object as the caller's
    }

    public static void main(String[] args) {
        int num = 10;
        byValue(num);
        System.out.println("after byValue: " + num);

        int[] arr = {1, 2, 3};
        changeArray(arr);
        System.out.println("after array change: " + arr[0]);
    }
}
