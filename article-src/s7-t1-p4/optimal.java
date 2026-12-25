import java.util.*;

class Solution {
    public String getPermutation(int n, int k) {
        // Step 1: numbers = [1..n], fact = (n-1)!  (ek starting number wale permutations)
        List<Integer> numbers = new ArrayList<>();
        int fact = 1;
        for (int i = 1; i < n; i++) {
            fact = fact * i;
            numbers.add(i);
        }
        numbers.add(n);

        // Step 2: 0-based banao → k-th permutation = index k - 1
        k = k - 1;
        StringBuilder ans = new StringBuilder();

        while (true) {
            // Step 3: k / fact = kaunse block me → wahi number agla digit
            ans.append(numbers.get(k / fact));
            numbers.remove(k / fact);
            if (numbers.isEmpty()) break;

            // Step 4: block ke andar position, aur block size chhota karo
            k = k % fact;
            fact = fact / numbers.size();
        }
        return ans.toString();
    }
}
