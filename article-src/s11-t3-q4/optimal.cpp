class Solution {
public:
    vector<int> maxCombinations(vector<int> a, vector<int> b, int k) {
        int n = a.size();
        sort(a.begin(), a.end());

        sort(b.begin(), b.end());                       // Step 1: dono sort
        priority_queue<array<int, 3>> pq;               // max-heap: {sum, i, j}
        set<pair<int, int>> seen;                       // (i, j) dobara na aaye
        pq.push({a[n - 1] + b[n - 1], n - 1, n - 1});   // sabse bada sum: dono ke last
        seen.insert({n - 1, n - 1});
        vector<int> ans;
        while ((int)ans.size() < k) {
            auto top = pq.top();   // Step 2: sabse bada sum nikaalo
            pq.pop();
            ans.push_back(top[0]);
            int i = top[1], j = top[2];

            if (i > 0 && seen.insert({i - 1, j}).second)   // Step 3: agle candidates (i-1, j)
                pq.push({a[i - 1] + b[j], i - 1, j});
            if (j > 0 && seen.insert({i, j - 1}).second)   // aur (i, j-1)
                pq.push({a[i] + b[j - 1], i, j - 1});
        }
        return ans;
    }
};
