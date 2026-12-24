class Solution {
public:
    vector<int> sortKSorted(vector<int> arr, int k) {
        vector<int> ans;
        priority_queue<int, vector<int>, greater<int>> pq;   // min-heap me max k+1 elements
        for (int x : arr) {
            pq.push(x);   // Step 1: window me daalo

            if ((int)pq.size() > k) {   // Step 2: k+1 ho gaye → sabse chhota apni final jagah
                ans.push_back(pq.top());
                pq.pop();
            }
        }

        while (!pq.empty()) {   // Step 3: bache hue order me
            ans.push_back(pq.top());
            pq.pop();
        }
        return ans;
    }
};
