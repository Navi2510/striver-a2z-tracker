class LFUCache {
    struct Node {
        int key, val, freq = 1;
        Node *prev = nullptr, *next = nullptr;
        Node(int k, int v) : key(k), val(v) {}
    };
    struct DList {                                     // doubly linked list with dummy ends
        Node* head = new Node(0, 0);
        Node* tail = new Node(0, 0);
        int size = 0;
        DList() { head->next = tail; tail->prev = head; }
        void addFront(Node* n) { n->next = head->next; n->prev = head; head->next->prev = n; head->next = n; size++; }
        void remove(Node* n) { n->prev->next = n->next; n->next->prev = n->prev; size--; }
        Node* removeLast() { Node* n = tail->prev; remove(n); return n; }
    };
    int cap, minFreq = 0;
    unordered_map<int, Node*> keyMap;
    unordered_map<int, DList*> freqMap;                // freq -> nodes, most recent first
    DList* listFor(int f) {
        if (!freqMap.count(f)) freqMap[f] = new DList();
        return freqMap[f];
    }
    void touch(Node* n) {                              // used once more: move to freq + 1
        DList* lst = freqMap[n->freq];
        lst->remove(n);
        if (n->freq == minFreq && lst->size == 0) minFreq++;
        n->freq++;
        listFor(n->freq)->addFront(n);
    }
public:
    LFUCache(int capacity) : cap(capacity) {}
    int get(int key) {
        if (!keyMap.count(key)) return -1;
        Node* n = keyMap[key];
        touch(n);
        return n->val;
    }
    void put(int key, int value) {
        if (cap == 0) return;
        if (keyMap.count(key)) { Node* n = keyMap[key]; n->val = value; touch(n); return; }
        if ((int)keyMap.size() == cap) {               // evict: lowest freq, least recent among them
            Node* lfu = freqMap[minFreq]->removeLast();
            keyMap.erase(lfu->key);
            delete lfu;
        }
        Node* fresh = new Node(key, value);
        keyMap[key] = fresh;
        listFor(1)->addFront(fresh);
        minFreq = 1;                                   // a brand-new key has freq 1
    }
};
