import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int marks = sc.nextInt();   // Step 1: marks input

        if (marks < 25)

            System.out.println("F");   // Step 2: upar se neeche ranges check (pehli jo match ho)
        else if (marks <= 44)
            System.out.println("E");
        else if (marks <= 49)
            System.out.println("D");
        else if (marks <= 59)
            System.out.println("C");
        else if (marks <= 79)
            System.out.println("B");
        else
            System.out.println("A");   // 80+ → A
    }
}
