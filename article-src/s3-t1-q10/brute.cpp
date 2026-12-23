class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        for (int x = 1; x <= N; x++) {   // Step 1: 1 se N tak har candidate
            bool found = false;

            for (int v : a) {   // Step 2: array me dhoondo
                if (v == x) {
                    found = true;
                    break;
                }
            }

            if (!found) return x;   // nahi mila → yahi missing
        }

        return -1;
    }
};
