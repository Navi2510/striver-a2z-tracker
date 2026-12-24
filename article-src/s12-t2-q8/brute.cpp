class Solution {
public:
    int pageFaults(vector<int>& pages, int C) {
        vector<int> mem;   // front = sabse purana use, end = abhi use
        int faults = 0;

        for (int p : pages) {
            // Step 1: memory me hai? (linear search)
            auto it = find(mem.begin(), mem.end(), p);
            if (it != mem.end()) {
                mem.erase(it);   // hit → end pe le jaayenge
            } else {
                // Step 2: miss → fault; jagah nahi to sabse purana hatao
                faults++;
                if ((int)mem.size() == C) mem.erase(mem.begin());
            }

            // Step 3: abhi use hua → end pe
            mem.push_back(p);
        }
        return faults;
    }
};
