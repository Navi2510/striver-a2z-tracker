class Solution {
public:
    vector<vector<string>> findLadders(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> dict(wordList.begin(), wordList.end());
        vector<vector<string>> res;

        // Step 1: queue me poore sequences (raaste) rakho
        queue<vector<string>> q;
        q.push({beginWord});
        dict.erase(beginWord);

        while (!q.empty() && res.empty()) {
            int size = q.size();
            vector<string> usedThisLevel;
            for (int k = 0; k < size; k++) {
                vector<string> seq = q.front();
                q.pop();
                string last = seq.back();

                // Step 2: end pahunch gaye → ye sequence answer (sabse chhota level)
                if (last == endWord) {
                    res.push_back(seq);
                    continue;
                }

                // Step 3: last word ke saare 1-letter neighbours se naye sequences
                for (size_t i = 0; i < last.size(); i++) {
                    char o = last[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        last[i] = ch;
                        if (dict.count(last)) {
                            seq.push_back(last);
                            q.push(seq);
                            seq.pop_back();
                            usedThisLevel.push_back(last);
                        }
                    }
                    last[i] = o;
                }
            }

            // Step 4: level khatam hone ke baad hi words hatao (same level ke dusre raaste bhi use kar sakein)
            for (auto& w : usedThisLevel) dict.erase(w);
        }
        return res;
    }
};
