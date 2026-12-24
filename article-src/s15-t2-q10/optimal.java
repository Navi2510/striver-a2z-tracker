import java.util.*;

class Solution {
    public int ladderLength(String beginWord, String endWord, List<String> wordList) {
        // Step 1: words ko set me (O(1) lookup); jo use ho jaaye use hata do
        Set<String> dict = new HashSet<>(wordList);
        Queue<String> q = new LinkedList<>();
        q.add(beginWord);
        dict.remove(beginWord);
        int steps = 1;

        while (!q.isEmpty()) {
            int size = q.size();
            for (int k = 0; k < size; k++) {
                String w = q.poll();
                if (w.equals(endWord)) return steps;

                // Step 2: har position pe a–z try karo → dict me ho to agla word
                char[] arr = w.toCharArray();
                for (int i = 0; i < arr.length; i++) {
                    char orig = arr[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        arr[i] = ch;
                        String nw = new String(arr);
                        if (dict.remove(nw)) q.add(nw);   // remove = visited mark
                    }
                    arr[i] = orig;
                }
            }

            // Step 3: ek level = ek transformation
            steps++;
        }
        return 0;
    }
}
