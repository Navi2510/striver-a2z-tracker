import java.util.*;

class LRUCache {
    private int cap;
    private List<int[]> list = new ArrayList<>();      // {key, value}, most recent at the end

    public LRUCache(int capacity) { cap = capacity; }

    private int find(int key) {
        for (int i = 0; i < list.size(); i++) if (list.get(i)[0] == key) return i;
        return -1;
    }
    public int get(int key) {
        int i = find(key);
        if (i == -1) return -1;
        int[] e = list.remove(i);
        list.add(e);                                       // now most recently used
        return e[1];
    }
    public void put(int key, int value) {
        int i = find(key);
        if (i != -1) list.remove(i);
        else if (list.size() == cap) list.remove(0);       // evict least recently used (front)
        list.add(new int[]{key, value});
    }
}
