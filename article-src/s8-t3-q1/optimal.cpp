class Solution {
public:
    vector<int> primeFactors(int n) {
        vector<int> ans;

        for (int i = 2; (long long)i * i <= n; i++) {   // Step 1: sirf √n tak
            if (n % i == 0) {
                ans.push_back(i);            // prime factor mila
                while (n % i == 0) n /= i;   // poora hatao
            }
        }

        if (n > 1) ans.push_back(n);   // Step 2: bacha >1 → khud ek bada prime
        return ans;
    }
};
