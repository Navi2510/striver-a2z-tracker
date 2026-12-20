class Solution {
public:
    bool isValid(string s) {
        bool changed = true;
        while (changed) {                          // repeat until nothing changes
            changed = false;
            for (string p : {"()", "[]", "{}"}) {
                size_t pos;
                while ((pos = s.find(p)) != string::npos) { s.erase(pos, 2); changed = true; }   // delete pairs
            }
        }
        return s.empty();
    }
};
