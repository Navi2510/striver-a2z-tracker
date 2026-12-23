class LRUCache {
    struct Node {
        int key, val;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), prev(nullptr), next(nullptr) {}
    };
    int cap;
    unordered_map<int, Node*> mp;
    Node* head = new Node(0, 0);   // dummy head/tail: head.next = sabse recent
    Node* tail = new Node(0, 0);
    void remove(Node* n) {   // node ko list se nikalo (O(1))
        n->prev->next = n->next;
        n->next->prev = n->prev;
    }

    void addFront(Node* n) {   // head ke baad lagao = most recent
        n->next = head->next;
        n->prev = head;
        head->next->prev = n;
        head->next = n;
    }

public:
    LRUCache(int capacity) : cap(capacity) {
        head->next = tail;
        tail->prev = head;
    }

    int get(int key) {
        if (!mp.count(key)) return -1;   // get Step 1: nahi hai → -1
        Node* n = mp[key];
        remove(n);

        addFront(n);   // get Step 2: front pe → recent
        return n->val;
    }

    void put(int key, int value) {
        if (mp.count(key)) {   // put Step 1: key hai → value update + front
            Node* n = mp[key];
            n->val = value;
            remove(n);
            addFront(n);
            return;
        }

        if ((int)mp.size() == cap) {   // put Step 2: full → tail.prev (LRU) hatao
            Node* lru = tail->prev;
            remove(lru);
            mp.erase(lru->key);
            delete lru;
        }

        Node* fresh = new Node(key, value);

        addFront(fresh);   // put Step 3: naya node front pe + map me
        mp[key] = fresh;
    }
};
