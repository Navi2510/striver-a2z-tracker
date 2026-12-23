class Solution {
public:
    bool isValid(string s) {
        bool changed = true;

        while (changed) {   // Step 1: jab tak kuch badle
            changed = false;
            for (string p : {"()", "[]", "{}"}) {
                size_t pos;
                while ((pos = s.find(p)) != string::npos) {   // bagal wale pairs hatao
                    s.erase(pos, 2);
                    changed = true;
                }
            }
        }

        return s.empty();   // Step 2: sab hat gaya → valid
    }
};
