import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));   // fast input: poori line ek saath padho
        StringTokenizer st = new StringTokenizer(br.readLine());
        int a = Integer.parseInt(st.nextToken());   // Step 2: numbers nikaalo
        int b = Integer.parseInt(st.nextToken());
        System.out.println("Sum = " + (a + b));   // Step 3: sum print
    }
}
