class Solution {
public:
    unordered_map<string, int> depth;
    vector<vector<string>> res;
    string begin;

    vector<vector<string>> findLadders(string beginWord, string endWord, vector<string>& wordList) {
        // Step 1: BFS se har word ka level (begin se kitne steps) nikaalo
        unordered_set<string> dict(wordList.begin(), wordList.end());
        depth.clear();
        res.clear();
        begin = beginWord;
        queue<string> q;
        q.push(beginWord);
        depth[beginWord] = 1;
        dict.erase(beginWord);
        while (!q.empty()) {
            string w = q.front();
            q.pop();
            if (w == endWord) break;
            int d = depth[w];
            for (size_t i = 0; i < w.size(); i++) {
                char o = w[i];
                for (char ch = 'a'; ch <= 'z'; ch++) {
                    w[i] = ch;
                    if (dict.erase(w)) {
                        depth[w] = d + 1;
                        q.push(w);
                    }
                }
                w[i] = o;
            }
        }

        // Step 2: end se ulta chalo, sirf level − 1 wale words pe → sirf shortest raaste
        if (depth.count(endWord)) {
            vector<string> path = {endWord};
            back(endWord, path);
        }
        return res;
    }

    void back(string w, vector<string>& path) {
        // Step 3: begin pahunche → raasta ulta karke answer
        if (w == begin) {
            res.push_back(vector<string>(path.rbegin(), path.rend()));
            return;
        }
        int d = depth[w];
        for (size_t i = 0; i < w.size(); i++) {
            char o = w[i];
            for (char ch = 'a'; ch <= 'z'; ch++) {
                w[i] = ch;
                auto it = depth.find(w);
                if (it != depth.end() && it->second == d - 1) {   // ek level upar
                    path.push_back(w);
                    back(w, path);
                    path.pop_back();
                }
            }
            w[i] = o;
        }
    }
};
