class Solution {
public:
    int pageFaults(vector<int>& pages, int C) {
        list<int> order;                               // front = sabse purana, back = abhi use
        unordered_map<int, list<int>::iterator> pos;   // page → list me uski jagah
        int faults = 0;

        for (int p : pages) {
            // Step 1: hit → list se hatao (O(1) iterator se)
            if (pos.count(p)) {
                order.erase(pos[p]);
            } else {
                // Step 2: miss → fault; full ho to sabse purana hatao
                faults++;
                if ((int)order.size() == C) {
                    pos.erase(order.front());
                    order.pop_front();
                }
            }

            // Step 3: abhi use hua → back pe
            order.push_back(p);
            pos[p] = prev(order.end());
        }
        return faults;
    }
};
