class Solution {
public:
    vector<int> jobSequencing(vector<int>& deadline, vector<int>& profit) {
        int n = deadline.size();
        vector<int> idx(n);
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: deadline ke order me jobs
        sort(idx.begin(), idx.end(), [&](int a, int b) {
            return deadline[a] < deadline[b];
        });
        priority_queue<int, vector<int>, greater<int>> pq;   // chune hue jobs ke profits (min top)
        int total = 0;

        // Step 2: job lo; din kam pad gaye to sabse kam profit wala hatao
        for (int i : idx) {
            pq.push(profit[i]);
            total += profit[i];
            if ((int)pq.size() > deadline[i]) {   // d din me max d jobs
                total -= pq.top();
                pq.pop();
            }
        }

        // Step 3: heap me bache jobs = answer
        return {(int)pq.size(), total};
    }
};
