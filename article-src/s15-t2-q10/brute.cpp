class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        // Step 1: BFS words pe; neighbour = list ka word jo sirf 1 letter alag
        unordered_set<string> used = {beginWord};
        queue<string> q;
        q.push(beginWord);
        int steps = 1;

        while (!q.empty()) {
            int size = q.size();
            for (int k = 0; k < size; k++) {
                string w = q.front();
                q.pop();
                if (w == endWord) return steps;

                // Step 2: poori list scan → 1-letter difference wale words
                for (auto& x : wordList) {
                    if (!used.count(x) && diffOne(w, x)) {
                        used.insert(x);
                        q.push(x);
                    }
                }
            }
            steps++;
        }
        return 0;
    }

    bool diffOne(const string& a, const string& b) {
        int d = 0;
        for (size_t i = 0; i < a.size(); i++)
            if (a[i] != b[i] && ++d > 1) return false;
        return d == 1;
    }
};
