class Twitter {
    vector<pair<int, int>> tweets;   // {userId, tweetId} post order me
    unordered_map<int, unordered_set<int>> follows;

public:
    void postTweet(int userId, int tweetId) {
        tweets.push_back({userId, tweetId});   // Step 1: global list ke end me
    }

    vector<int> getNewsFeed(int userId) {
        vector<int> feed;
        auto& f = follows[userId];

        for (int i = (int)tweets.size() - 1; i >= 0 && feed.size() < 10; i--) {   // Step 2: naye se purane tak scan
            int u = tweets[i].first;
            if (u == userId || f.count(u)) feed.push_back(tweets[i].second);   // khud ka ya followee ka → feed me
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
