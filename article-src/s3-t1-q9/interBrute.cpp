class Solution {
public:
    vector<int> findIntersection(vector<int>& a, vector<int>& b) {
        int n = a.size(), m = b.size();
        vector<bool> vis(m, false);   // b[j] already use ho gaya?
        vector<int> res;

        for (int i = 0; i < n; i++) {   // Step 1: a ka har element
            for (int j = 0; j < m; j++) {
                if (a[i] == b[j] && !vis[j]) {   // Step 2: b me unused match mila
                    res.push_back(a[i]);
                    vis[j] = true;   // is b[j] ko dobara mat use karo
                    break;
                }

                if (b[j] > a[i]) break;   // sorted: aage aur bade → match nahi
            }
        }

        return res;
    }
};
