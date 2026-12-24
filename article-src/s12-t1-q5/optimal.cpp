class Solution {
public:
    bool checkValidString(string s) {
        int mn = 0, mx = 0;   // open brackets ki possible range

        for (char c : s) {
            // Step 1: range update
            if (c == '(') {
                mn++;
                mx++;
            } else if (c == ')') {
                mn--;
                mx--;
            } else {   // '*' → ')' maano to min−1, '(' maano to max+1
                mn--;
                mx++;
            }

            // Step 2: max < 0 → kisi bhi tarah close zyada
            if (mx < 0) return false;

            // Step 3: min negative nahi ho sakta
            if (mn < 0) mn = 0;
        }

        // Step 4: 0 open possible hai?
        return mn == 0;
    }
};
