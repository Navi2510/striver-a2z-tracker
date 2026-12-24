class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        // Step 1: words ko set me (O(1) lookup); jo use ho jaaye use hata do
        unordered_set<string> dict(wordList.begin(), wordList.end());
        queue<string> q;
        q.push(beginWord);
        dict.erase(beginWord);
        int steps = 1;

        while (!q.empty()) {
            int size = q.size();
            for (int k = 0; k < size; k++) {
                string w = q.front();
                q.pop();
                if (w == endWord) return steps;

                // Step 2: har position pe a–z try karo → dict me ho to agla word
                for (size_t i = 0; i < w.size(); i++) {
                    char orig = w[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        w[i] = ch;
                        if (dict.erase(w)) q.push(w);   // erase = visited mark
                    }
                    w[i] = orig;
                }
            }

            // Step 3: ek level = ek transformation
            steps++;
        }
        return 0;
    }
};
