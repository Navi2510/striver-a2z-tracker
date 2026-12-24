class Solution {
public:
    long long minCost(vector<int> arr) {
        priority_queue<long long, vector<long long>, greater<long long>> pq(arr.begin(), arr.end());   // Step 1: min-heap
        long long cost = 0;
        while (pq.size() > 1) {
            long long a = pq.top();

            pq.pop();   // Step 2: do sabse chhoti
            long long b = pq.top();
            pq.pop();
            cost += a + b;   // jodne ka cost

            pq.push(a + b);   // Step 3: nayi rope heap me
        }
        return cost;
    }
};
