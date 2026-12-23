class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) {
        int n = stations.size();
        vector<int> howMany(n - 1, 0);
        priority_queue<pair<double, int>> pq;   // max-heap: {section length, gap index}

        // Step 1: har gap heap me
        for (int i = 0; i < n - 1; i++) pq.push({(double)(stations[i + 1] - stations[i]), i});

        for (int s = 1; s <= k; s++) {   // Step 2: k baar: sabse lamba section nikalo
            auto top = pq.top();
            pq.pop();
            int i = top.second;
            howMany[i]++;   // us gap me station
            double diff = stations[i + 1] - stations[i];
            pq.push({diff / (howMany[i] + 1), i});   // naya section length wapas heap me
        }

        return pq.top().first;   // Step 3: top = sabse lamba
    }
};
