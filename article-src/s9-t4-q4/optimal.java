import java.util.*;

class LRUCache {
    private static class Node {
        int key, val;
        Node prev, next;
        Node(int k, int v) {
            key = k;
            val = v;
        }
    }

    private final int cap;
    private final Map<Integer, Node> map = new HashMap<>();
    private final Node head = new Node(0, 0), tail = new Node(0, 0);   // dummy head/tail: head.next = sabse recent

    public LRUCache(int capacity) {
        cap = capacity;
        head.next = tail;
        tail.prev = head;
    }

    private void remove(Node n) {   // node ko list se nikalo (O(1))
        n.prev.next = n.next;
        n.next.prev = n.prev;
    }

    private void addFront(Node n) {   // head ke baad lagao = most recent
        n.next = head.next;
        n.prev = head;
        head.next.prev = n;
        head.next = n;
    }

    public int get(int key) {
        Node n = map.get(key);

        if (n == null) return -1;   // get Step 1: nahi hai → -1
        remove(n);

        addFront(n);   // get Step 2: front pe → recent
        return n.val;
    }

    public void put(int key, int value) {
        Node n = map.get(key);

        if (n != null) {   // put Step 1: key hai → value update + front
            n.val = value;
            remove(n);
            addFront(n);
            return;
        }

        if (map.size() == cap) {   // put Step 2: full → tail.prev (LRU) hatao
            Node lru = tail.prev;
            remove(lru);
            map.remove(lru.key);
        }

        Node fresh = new Node(key, value);

        addFront(fresh);   // put Step 3: naya node front pe + map me
        map.put(key, fresh);
    }
}
