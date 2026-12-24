import java.util.*;

class Solution {
    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        Set<String> dict = new HashSet<>(wordList);
        List<List<String>> res = new ArrayList<>();

        // Step 1: queue me poore sequences (raaste) rakho
        Queue<List<String>> q = new LinkedList<>();
        q.add(new ArrayList<>(List.of(beginWord)));
        dict.remove(beginWord);

        while (!q.isEmpty() && res.isEmpty()) {
            int size = q.size();
            List<String> usedThisLevel = new ArrayList<>();
            for (int k = 0; k < size; k++) {
                List<String> seq = q.poll();
                String last = seq.get(seq.size() - 1);

                // Step 2: end pahunch gaye → ye sequence answer (sabse chhota level)
                if (last.equals(endWord)) {
                    res.add(seq);
                    continue;
                }

                // Step 3: last word ke saare 1-letter neighbours se naye sequences
                char[] a = last.toCharArray();
                for (int i = 0; i < a.length; i++) {
                    char o = a[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        a[i] = ch;
                        String nw = new String(a);
                        if (dict.contains(nw)) {
                            List<String> ns = new ArrayList<>(seq);
                            ns.add(nw);
                            q.add(ns);
                            usedThisLevel.add(nw);
                        }
                    }
                    a[i] = o;
                }
            }

            // Step 4: level khatam hone ke baad hi words hatao (same level ke dusre raaste bhi use kar sakein)
            for (String w : usedThisLevel) dict.remove(w);
        }
        return res;
    }
}
