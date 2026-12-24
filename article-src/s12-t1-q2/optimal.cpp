class Solution {
public:
    double fractionalKnapsack(vector<int>& val, vector<int>& wt, int W) {
        int n = val.size();
        vector<int> idx(n);
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: value/weight ratio ke hisaab se bada pehle
        sort(idx.begin(), idx.end(), [&](int a, int b) {
            return (double)val[a] / wt[a] > (double)val[b] / wt[b];
        });
        double total = 0;

        // Step 2: order me bharte jao
        for (int i : idx) {
            if (wt[i] <= W) {   // poora aa gaya
                total += val[i];
                W -= wt[i];
            } else {   // bachi jagah ka hissa lo aur ruk jao
                total += (double)val[i] / wt[i] * W;
                break;
            }
        }
        return total;
    }
};
