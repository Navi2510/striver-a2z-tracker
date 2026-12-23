import java.util.*;

class Solution {
    public int[] swap(int a, int b) {
        int temp = a;   // Step 1: a ko bachao

        a = b;   // Step 2: a me b

        b = temp;   // Step 3: b me purana a
        return new int[] {a, b};
    }
}
