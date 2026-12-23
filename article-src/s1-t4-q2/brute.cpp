class Solution {
public:
    int reverse(int x) {
        // Step 1: sign yaad rakho
        bool neg = x < 0;

        string s = to_string(llabs((long long)x));   // Step 2: number ko string banao (bina minus)

        std::reverse(s.begin(), s.end());   // Step 3: "123" → "321"
        long long val = stoll(s);
        if (neg) val = -val;   // sign wapas lagao

        if (val > INT_MAX || val < INT_MIN) return 0;   // Step 4: int range ke bahar → 0
        return (int)val;
    }
};
