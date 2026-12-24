import java.util.*;

class DSU {
    int[] parent, size;

    DSU(int n) {
        parent = new int[n];
        size = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
    }

    // root dhoondo + path compression (raaste ke sab seedha root se jud jaate)
    int find(int x) {
        if (parent[x] == x) return x;
        return parent[x] = find(parent[x]);
    }

    // chhota group bade ke neeche; pehle se same group → false
    boolean unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (size[a] < size[b]) {
            int t = a;
            a = b;
            b = t;
        }
        parent[b] = a;
        size[a] += size[b];
        return true;
    }
}

class Solution {
    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        int n = accounts.size();
        DSU d = new DSU(n);

        // Step 1: email → pehla account jisme dikha; dobara dikhe to dono accounts jodo
        Map<String, Integer> owner = new HashMap<>();
        for (int i = 0; i < n; i++) {
            for (int j = 1; j < accounts.get(i).size(); j++) {
                String mail = accounts.get(i).get(j);
                if (owner.containsKey(mail)) d.unite(i, owner.get(mail));
                else owner.put(mail, i);
            }
        }

        // Step 2: har email apne account ke root ke paas
        Map<Integer, List<String>> group = new HashMap<>();
        for (Map.Entry<String, Integer> e : owner.entrySet())
            group.computeIfAbsent(d.find(e.getValue()), k -> new ArrayList<>()).add(e.getKey());

        // Step 3: emails sort, aage naam
        List<List<String>> res = new ArrayList<>();
        for (Map.Entry<Integer, List<String>> g : group.entrySet()) {
            List<String> mails = g.getValue();
            Collections.sort(mails);
            List<String> row = new ArrayList<>();
            row.add(accounts.get(g.getKey()).get(0));
            row.addAll(mails);
            res.add(row);
        }
        return res;
    }
}
