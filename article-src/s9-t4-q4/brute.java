import java.util.*;

class LRUCache {
    private int cap;
    private List<int[]> list = new ArrayList<>();

    public LRUCache(int capacity) {
        cap = capacity;
    }

    private int find(int key) {
        // key ki position (O(n))
        for (int i = 0; i < list.size(); i++)
            if (list.get(i)[0] == key) return i;
        return -1;
    }

    public int get(int key) {
        int i = find(key);
        if (i == -1) return -1;   // get: nahi hai
        int[] e = list.remove(i);
        list.add(e);   // end pe → sabse recent
        return e[1];
    }

    public void put(int key, int value) {
        int i = find(key);
        if (i != -1)
            list.remove(i);
        else if (list.size() == cap)
            list.remove(0);   // put: full → front (LRU) hatao
        list.add(new int[] {key, value});
    }
}
