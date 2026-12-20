class LRUCache {
    struct Node {
        int key, val;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), prev(nullptr), next(nullptr) {}
    };
    int cap;
    unordered_map<int, Node*> mp;
    Node* head = new Node(0, 0);                       // dummies: head->next = most recent
    Node* tail = new Node(0, 0);
    void remove(Node* n) { n->prev->next = n->next; n->next->prev = n->prev; }
    void addFront(Node* n) {
        n->next = head->next; n->prev = head;
        head->next->prev = n; head->next = n;
    }
public:
    LRUCache(int capacity) : cap(capacity) { head->next = tail; tail->prev = head; }
    int get(int key) {
        if (!mp.count(key)) return -1;
        Node* n = mp[key];
        remove(n);
        addFront(n);                                       // mark as most recently used
        return n->val;
    }
    void put(int key, int value) {
        if (mp.count(key)) {                               // update existing
            Node* n = mp[key];
            n->val = value;
            remove(n);
            addFront(n);
            return;
        }
        if ((int)mp.size() == cap) {                       // evict the least recently used
            Node* lru = tail->prev;
            remove(lru);
            mp.erase(lru->key);
            delete lru;
        }
        Node* fresh = new Node(key, value);
        addFront(fresh);
        mp[key] = fresh;
    }
};
