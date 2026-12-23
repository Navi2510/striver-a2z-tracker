class Solution {
public:
    double minmaxGasDist(vector<int>& stations, int k) {
        int n = stations.size();
        vector<int> howMany(n - 1, 0);   // har gap me kitne naye stations

        for (int s = 1; s <= k; s++) {   // Step 1: k stations ek-ek karke
            double maxSection = -1;
            int maxInd = -1;
            for (int i = 0; i < n - 1; i++) {
                double diff = stations[i + 1] - stations[i];
                double section = diff / (howMany[i] + 1);   // is gap ka current section
                if (section > maxSection) {
                    maxSection = section;
                    maxInd = i;
                }
            }

            howMany[maxInd]++;   // Step 2: sabse lamba section wale gap me station
        }

        double ans = -1;   // Step 3: final sabse lamba section
        for (int i = 0; i < n - 1; i++) {
            double diff = stations[i + 1] - stations[i];
            ans = max(ans, diff / (howMany[i] + 1));
        }

        return ans;
    }
};
