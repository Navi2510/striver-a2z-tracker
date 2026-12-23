class Solution {
    public boolean isPrime(int n) {
        if (n < 2) return false;   // Step 1: 0 aur 1 prime nahi

        for (int i = 2; (long) i * i <= n; i++) {   // Step 2: sirf i*i <= n tak (13 → i = 2, 3)
            if (n % i == 0) return false;           // koi factor mila → prime nahi
        }

        return true;   // Step 3: koi factor nahi → prime
    }
}
