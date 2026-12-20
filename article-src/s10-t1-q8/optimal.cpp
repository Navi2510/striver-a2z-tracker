class Solution {
public:
    int maxScore(vector<int>& cardPoints, int k) {
        int n = cardPoints.size(), sum = 0;
        for (int i = 0; i < k; i++) sum += cardPoints[i];  // all k from the front
        int best = sum;
        for (int i = 1; i <= k; i++) {                     // give back one front card, take one back card
            sum -= cardPoints[k - i];
            sum += cardPoints[n - i];
            best = max(best, sum);
        }
        return best;
    }
};
