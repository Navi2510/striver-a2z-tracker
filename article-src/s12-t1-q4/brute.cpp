class Solution {
public:
    bool lemonadeChange(vector<int>& bills) {
        vector<int> drawer;   // galle me saare notes

        for (int b : bills) {
            // Step 1: note galle me daalo, kitna wapas dena hai
            drawer.push_back(b);
            int change = b - 5;

            // Step 2: bade notes pehle dete hue change banao
            sort(drawer.rbegin(), drawer.rend());
            for (int i = 0; i < (int)drawer.size() && change > 0;) {
                if (drawer[i] <= change) {   // ye note change me de sakte
                    change -= drawer[i];
                    drawer.erase(drawer.begin() + i);
                } else {
                    i++;
                }
            }

            // Step 3: change poora nahi hua to fail
            if (change > 0) return false;
        }
        return true;
    }
};
