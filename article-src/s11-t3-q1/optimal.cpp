class Twitter {
    int time = 0;                                        // har tweet ka timestamp
    unordered_map<int, vector<pair<int, int>>> tweets;   // user → {time, tweetId} list
    unordered_map<int, unordered_set<int>> follows;

public:
    void postTweet(int userId, int tweetId) {
        tweets[userId].push_back({time++, tweetId});   // Step 1: user ki list me
    }

    vector<int> getNewsFeed(int userId) {
        unordered_set<int> users = follows[userId];
        users.insert(userId);               // khud bhi
        priority_queue<array<int, 4>> pq;   // max-heap on time: {time, tweetId, user, index}
        for (int u : users) {
            auto& t = tweets[u];

            if (!t.empty()) {   // Step 2: har user ka latest tweet heap me
                int i = t.size() - 1;
                pq.push({t[i].first, t[i].second, u, i});
            }
        }
        vector<int> feed;
        while (!pq.empty() && feed.size() < 10) {
            auto top = pq.top();   // Step 3: sabse naya nikaalo
            pq.pop();
            feed.push_back(top[1]);
            if (top[3] > 0) {   // usi user ka pichhla tweet heap me
                auto& p = tweets[top[2]][top[3] - 1];
                pq.push({p.first, p.second, top[2], top[3] - 1});
            }
        }
        return feed;
    }

    void follow(int followerId, int followeeId) {
        follows[followerId].insert(followeeId);
    }

    void unfollow(int followerId, int followeeId) {
        follows[followerId].erase(followeeId);
    }
};
