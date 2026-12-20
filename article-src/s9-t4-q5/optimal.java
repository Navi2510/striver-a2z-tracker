import java.util.*;

class LFUCache {
    private static class Node {
        int key, val, freq = 1;
        Node prev, next;
        Node(int k, int v) { key = k; val = v; }
    }
    private static class DList {                       // doubly linked list with dummy ends
        Node head = new Node(0, 0), tail = new Node(0, 0);
        int size = 0;
        DList() { head.next = tail; tail.prev = head; }
        void addFront(Node n) { n.next = head.next; n.prev = head; head.next.prev = n; head.next = n; size++; }
        void remove(Node n) { n.prev.next = n.next; n.next.prev = n.prev; size--; }
        Node removeLast() { Node n = tail.prev; remove(n); return n; }
    }
    private final int cap;
    private int minFreq = 0;
    private final Map<Integer, Node> keyMap = new HashMap<>();
    private final Map<Integer, DList> freqMap = new HashMap<>();   // freq -> nodes, most recent first

    public LFUCache(int capacity) { cap = capacity; }

    private void touch(Node n) {                       // used once more: move to freq + 1
        DList list = freqMap.get(n.freq);
        list.remove(n);
        if (n.freq == minFreq && list.size == 0) minFreq++;
        n.freq++;
        freqMap.computeIfAbsent(n.freq, f -> new DList()).addFront(n);
    }
    public int get(int key) {
        Node n = keyMap.get(key);
        if (n == null) return -1;
        touch(n);
        return n.val;
    }
    public void put(int key, int value) {
        if (cap == 0) return;
        Node n = keyMap.get(key);
        if (n != null) { n.val = value; touch(n); return; }
        if (keyMap.size() == cap) {                    // evict: lowest freq, least recent among them
            Node lfu = freqMap.get(minFreq).removeLast();
            keyMap.remove(lfu.key);
        }
        Node fresh = new Node(key, value);
        keyMap.put(key, fresh);
        freqMap.computeIfAbsent(1, f -> new DList()).addFront(fresh);
        minFreq = 1;                                   // a brand-new key has freq 1
    }
}
