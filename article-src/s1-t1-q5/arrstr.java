public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 20, 30, 40};
        for (int i = 0; i < arr.length; i++) {
            System.out.print(arr[i] + " ");
        }
        System.out.println();
        System.out.println("length = " + arr.length);

        String s = "hello";
        System.out.println(s.charAt(1) + " " + s.length());
        StringBuilder sb = new StringBuilder(s);
        sb.setCharAt(0, 'H');        // String itself can't change
        System.out.println(sb.toString());
    }
}
