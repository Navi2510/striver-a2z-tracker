class LRUCache {
    int cap;
    vector<pair<int, int>> lst;                        // {key, value}, most recent at the end
    int find(int key) {
        for (int i = 0; i < (int)lst.size(); i++) if (lst[i].first == key) return i;
        return -1;
    }
public:
    LRUCache(int capacity) : cap(capacity) {}
    int get(int key) {
        int i = find(key);
        if (i == -1) return -1;
        auto e = lst[i];
        lst.erase(lst.begin() + i);
        lst.push_back(e);                                  // now most recently used
        return e.second;
    }
    void put(int key, int value) {
        int i = find(key);
        if (i != -1) lst.erase(lst.begin() + i);
        else if ((int)lst.size() == cap) lst.erase(lst.begin());   // evict least recently used (front)
        lst.push_back({key, value});
    }
};
