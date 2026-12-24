import java.util.*;

class Twitter {
    private int time = 0;                                         // har tweet ka timestamp
    private Map<Integer, List<int[]>> tweets = new HashMap<>();   // user → {time, tweetId} list
    private Map<Integer, Set<Integer>> follows = new HashMap<>();

    public void postTweet(int userId, int tweetId) {
        tweets.computeIfAbsent(userId, x -> new ArrayList<>()).add(new int[] {time++, tweetId});   // Step 1: user ki list me
    }

    public List<Integer> getNewsFeed(int userId) {
        Set<Integer> users = new HashSet<>(follows.getOrDefault(userId, new HashSet<>()));
        users.add(userId);                                                      // khud bhi
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> b[0] - a[0]);   // max-heap on time: {time, tweetId, user, index}
        for (int u : users) {
            List<int[]> t = tweets.get(u);

            if (t != null && !t.isEmpty()) {   // Step 2: har user ka latest tweet heap me
                int i = t.size() - 1;
                pq.add(new int[] {t.get(i)[0], t.get(i)[1], u, i});
            }
        }
        List<Integer> feed = new ArrayList<>();
        while (!pq.isEmpty() && feed.size() < 10) {
            int[] top = pq.poll();   // Step 3: sabse naya nikaalo
            feed.add(top[1]);
            if (top[3] > 0) {   // usi user ka pichhla tweet heap me
                int[] prev = tweets.get(top[2]).get(top[3] - 1);
                pq.add(new int[] {prev[0], prev[1], top[2], top[3] - 1});
            }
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
