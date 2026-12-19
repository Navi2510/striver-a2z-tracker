class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) {
        int n = stations.size();
        vector<int> howMany(n - 1, 0);                // new stations put in each gap
        for (int s = 1; s <= k; s++) {
            double maxSection = -1; int maxInd = -1;
            for (int i = 0; i < n - 1; i++) {
                double diff = stations[i + 1] - stations[i];
                double section = diff / (howMany[i] + 1);
                if (section > maxSection) { maxSection = section; maxInd = i; }
            }
            howMany[maxInd]++;                        // split the currently longest section
        }
        double ans = -1;
        for (int i = 0; i < n - 1; i++) {
            double diff = stations[i + 1] - stations[i];
            ans = max(ans, diff / (howMany[i] + 1));
        }
        return ans;
    }
};
