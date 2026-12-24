class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        vector<int> cnt(26, 0);
        for (char c : tasks) cnt[c - 'A']++;
        priority_queue<int> pq;   // max-heap of counts
        for (int c : cnt)
            if (c > 0) pq.push(c);
        queue<pair<int, int>> cool;   // {bacha count, kis time pe wapas aa sakta}
        int time = 0;
        while (!pq.empty() || !cool.empty()) {
            time++;   // Step 1: ek time unit
            if (!pq.empty()) {
                int c = pq.top() - 1;   // Step 2: sabse zyada bacha task chalao
                pq.pop();
                if (c > 0) cool.push({c, time + n});   // cooldown me daalo
            }

            if (!cool.empty() && cool.front().second == time) {   // Step 3: cooldown khatam → wapas heap
                pq.push(cool.front().first);
                cool.pop();
            }
        }
        return time;
    }
};
