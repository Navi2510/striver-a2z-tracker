class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) {
        int n = stations.size();
        vector<int> howMany(n - 1, 0);
        priority_queue<pair<double, int>> pq;         // {section length, gap index}
        for (int i = 0; i < n - 1; i++) pq.push({(double) (stations[i + 1] - stations[i]), i});
        for (int s = 1; s <= k; s++) {
            auto top = pq.top(); pq.pop();            // longest section right now
            int i = top.second;
            howMany[i]++;
            double diff = stations[i + 1] - stations[i];
            pq.push({diff / (howMany[i] + 1), i});
        }
        return pq.top().first;
    }
};
