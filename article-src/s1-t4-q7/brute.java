class Solution {
    public boolean isPrime(int n) {
        int cnt = 0;

        for (int i = 1; i <= n; i++) {   // Step 1: 1 se n tak divisors gino
            if (n % i == 0) cnt++;       // divisor mila
        }

        return cnt == 2;   // Step 2: sirf 1 aur n → prime
    }
}
