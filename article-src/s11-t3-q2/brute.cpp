class Solution {
public:
    long long minCost(vector<int> arr) {
        vector<long long> ropes(arr.begin(), arr.end());
        long long cost = 0;
        while (ropes.size() > 1) {
            sort(ropes.begin(), ropes.end());   // Step 1: har baar sort

            long long a = ropes[0], b = ropes[1];   // Step 2: do sabse chhote
            ropes.erase(ropes.begin(), ropes.begin() + 2);
            cost += a + b;   // jodne ka cost

            ropes.push_back(a + b);   // Step 3: nayi rope wapas
        }
        return cost;
    }
};
