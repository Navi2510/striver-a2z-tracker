import java.util.*;

class Solution {
    private Map<String, Integer> depth = new HashMap<>();
    private List<List<String>> res = new ArrayList<>();
    private String begin;

    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        // Step 1: BFS se har word ka level (begin se kitne steps) nikaalo
        Set<String> dict = new HashSet<>(wordList);
        depth.clear();
        res.clear();
        begin = beginWord;
        Queue<String> q = new LinkedList<>();
        q.add(beginWord);
        depth.put(beginWord, 1);
        dict.remove(beginWord);
        while (!q.isEmpty()) {
            String w = q.poll();
            if (w.equals(endWord)) break;
            char[] a = w.toCharArray();
            for (int i = 0; i < a.length; i++) {
                char o = a[i];
                for (char ch = 'a'; ch <= 'z'; ch++) {
                    a[i] = ch;
                    String nw = new String(a);
                    if (dict.remove(nw)) {
                        depth.put(nw, depth.get(w) + 1);
                        q.add(nw);
                    }
                }
                a[i] = o;
            }
        }

        // Step 2: end se ulta chalo, sirf level − 1 wale words pe → sirf shortest raaste
        if (depth.containsKey(endWord)) {
            List<String> path = new ArrayList<>();
            path.add(endWord);
            back(endWord, path);
        }
        return res;
    }

    private void back(String w, List<String> path) {
        // Step 3: begin pahunche → raasta ulta karke answer
        if (w.equals(begin)) {
            List<String> p = new ArrayList<>(path);
            Collections.reverse(p);
            res.add(p);
            return;
        }
        int d = depth.get(w);
        char[] a = w.toCharArray();
        for (int i = 0; i < a.length; i++) {
            char o = a[i];
            for (char ch = 'a'; ch <= 'z'; ch++) {
                a[i] = ch;
                String nw = new String(a);
                if (depth.containsKey(nw) && depth.get(nw) == d - 1) {   // ek level upar
                    path.add(nw);
                    back(nw, path);
                    path.remove(path.size() - 1);
                }
            }
            a[i] = o;
        }
    }
}
