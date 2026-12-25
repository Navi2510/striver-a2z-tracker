class Solution {
public:
    string getPermutation(int n, int k) {
        // Step 1: numbers = [1..n], fact = (n-1)!  (ek starting number wale permutations)
        vector<int> numbers;
        int fact = 1;
        for (int i = 1; i < n; i++) {
            fact = fact * i;
            numbers.push_back(i);
        }
        numbers.push_back(n);

        // Step 2: 0-based banao → k-th permutation = index k - 1
        k = k - 1;
        string ans = "";

        while (true) {
            // Step 3: k / fact = kaunse block me → wahi number agla digit
            ans += to_string(numbers[k / fact]);
            numbers.erase(numbers.begin() + k / fact);
            if (numbers.empty()) break;

            // Step 4: block ke andar position, aur block size chhota karo
            k = k % fact;
            fact = fact / numbers.size();
        }
        return ans;
    }
};
