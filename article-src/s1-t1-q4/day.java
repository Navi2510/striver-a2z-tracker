import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int day = sc.nextInt();   // Step 1: day number input

        switch (day) {   // Step 2: number ke hisaab se case
            case 1:
                System.out.println("Monday");
                break;   // break na ho to agla case bhi chal jaata
            case 2:
                System.out.println("Tuesday");
                break;
            case 3:
                System.out.println("Wednesday");
                break;
            case 4:
                System.out.println("Thursday");
                break;
            case 5:
                System.out.println("Friday");
                break;
            case 6:
                System.out.println("Saturday");
                break;
            case 7:
                System.out.println("Sunday");
                break;
            default:
                System.out.println("Invalid");   // 1-7 ke bahar → Invalid
        }
    }
}
