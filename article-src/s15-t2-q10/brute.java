import java.util.*;

class Solution {
    public int ladderLength(String beginWord, String endWord, List<String> wordList) {
        // Step 1: BFS words pe; neighbour = list ka word jo sirf 1 letter alag
        Set<String> used = new HashSet<>();
        Queue<String> q = new LinkedList<>();
        q.add(beginWord);
        used.add(beginWord);
        int steps = 1;

        while (!q.isEmpty()) {
            int size = q.size();
            for (int k = 0; k < size; k++) {
                String w = q.poll();
                if (w.equals(endWord)) return steps;

                // Step 2: poori list scan → 1-letter difference wale words
                for (String x : wordList) {
                    if (!used.contains(x) && diffOne(w, x)) {
                        used.add(x);
                        q.add(x);
                    }
                }
            }
            steps++;
        }
        return 0;
    }

    private boolean diffOne(String a, String b) {
        int d = 0;
        for (int i = 0; i < a.length(); i++)
            if (a.charAt(i) != b.charAt(i) && ++d > 1) return false;
        return d == 1;
    }
}
