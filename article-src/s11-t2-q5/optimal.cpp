class Solution {
public:
    vector<int> replaceWithRank(vector<int> arr) {
        priority_queue<int, vector<int>, greater<int>> pq(arr.begin(), arr.end());   // Step 1: min-heap me sab
        unordered_map<int, int> rank;
        int r = 1;
        while (!pq.empty()) {
            int x = pq.top();   // Step 2: chhote se bada nikaalo
            pq.pop();
            if (!rank.count(x)) rank[x] = r++;   // naya value → agla rank (duplicate same rank)
        }
        vector<int> ans;

        for (int x : arr) ans.push_back(rank[x]);   // Step 3: map se rank
        return ans;
    }
};
