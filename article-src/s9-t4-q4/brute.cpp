class LRUCache {
    int cap;
    vector<pair<int, int>> lst;
    int find(int key) {
        // key ki position (O(n))
        for (int i = 0; i < (int)lst.size(); i++)
            if (lst[i].first == key) return i;
        return -1;
    }

public:
    LRUCache(int capacity) : cap(capacity) {}
    int get(int key) {
        int i = find(key);
        if (i == -1) return -1;   // get: nahi hai
        auto e = lst[i];
        lst.erase(lst.begin() + i);
        lst.push_back(e);   // end pe → sabse recent
        return e.second;
    }

    void put(int key, int value) {
        int i = find(key);
        if (i != -1)
            lst.erase(lst.begin() + i);
        else if ((int)lst.size() == cap)
            lst.erase(lst.begin());   // put: full → front (LRU) hatao
        lst.push_back({key, value});
    }
};
