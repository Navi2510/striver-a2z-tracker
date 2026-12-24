import java.util.*;

class Twitter {
    private List<int[]> tweets = new ArrayList<>();   // {userId, tweetId} post order me
    private Map<Integer, Set<Integer>> follows = new HashMap<>();

    public void postTweet(int userId, int tweetId) {
        tweets.add(new int[] {userId, tweetId});   // Step 1: global list ke end me
    }

    public List<Integer> getNewsFeed(int userId) {
        Set<Integer> f = follows.getOrDefault(userId, new HashSet<>());
        List<Integer> feed = new ArrayList<>();

        for (int i = tweets.size() - 1; i >= 0 && feed.size() < 10; i--) {   // Step 2: naye se purane tak scan
            int u = tweets.get(i)[0];
            if (u == userId || f.contains(u)) feed.add(tweets.get(i)[1]);   // khud ka ya followee ka → feed me
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        follows.computeIfAbsent(followerId, x -> new HashSet<>()).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        if (follows.containsKey(followerId)) follows.get(followerId).remove(followeeId);
    }
}
