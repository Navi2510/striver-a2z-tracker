import java.util.*;

class LFUCache {
    private static class Node {
        int key, val, freq = 1;
        Node prev, next;
        Node(int k, int v) {
            key = k;
            val = v;
        }
    }

    private static class DList {
        Node head = new Node(0, 0), tail = new Node(0, 0);
        int size = 0;
        DList() {
            head.next = tail;
            tail.prev = head;
        }

        void addFront(Node n) {   // DList: front pe jodo (most recent)
            n.next = head.next;
            n.prev = head;
            head.next.prev = n;
            head.next = n;
            size++;
        }

        void remove(Node n) {
            n.prev.next = n.next;
            n.next.prev = n.prev;
            size--;
        }

        Node removeLast() {   // DList: sabse purana hatao
            Node n = tail.prev;
            remove(n);
            return n;
        }
    }

    private final int cap;
    private int minFreq = 0;
    private final Map<Integer, Node> keyMap = new HashMap<>();
    private final Map<Integer, DList> freqMap = new HashMap<>();   // freq → us freq ke nodes (recent pehle)

    public LFUCache(int capacity) {
        cap = capacity;
    }

    private void touch(Node n) {   // ek baar aur use → freq+1 list me
        DList list = freqMap.get(n.freq);
        list.remove(n);
        if (n.freq == minFreq && list.size == 0) minFreq++;   // min freq wali list khaali → minFreq badhao
        n.freq++;
        freqMap.computeIfAbsent(n.freq, f -> new DList()).addFront(n);
    }

    public int get(int key) {
        Node n = keyMap.get(key);
        if (n == null) return -1;   // get: nahi hai
        touch(n);
        return n.val;
    }

    public void put(int key, int value) {
        if (cap == 0) return;   // capacity 0 → kuch nahi
        Node n = keyMap.get(key);

        if (n != null) {   // put Step 1: key hai → update + touch
            n.val = value;
            touch(n);
            return;
        }

        if (keyMap.size() == cap) {   // put Step 2: full → minFreq list ka last (LFU, tie pe LRU) hatao
            Node lfu = freqMap.get(minFreq).removeLast();
            keyMap.remove(lfu.key);
        }

        Node fresh = new Node(key, value);
        keyMap.put(key, fresh);
        freqMap.computeIfAbsent(1, f -> new DList()).addFront(fresh);

        minFreq = 1;   // put Step 3: nayi key freq 1
    }
}
