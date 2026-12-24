class MinHeap {
    vector<int> v;   // hamesha sorted rakhenge
public:
    // Step 1: insert → sahi jagah dhoondo aur wahan daalo (O(n))
    void insert(int x) {
        int i = 0;
        while (i < (int)v.size() && v[i] < x) i++;   // pehla bada element
        v.insert(v.begin() + i, x);
    }

    // Step 2: min = sabse pehla element
    int getMin() {
        return v.empty() ? -1 : v[0];
    }

    // Step 3: extract → pehla nikaalo (baaki shift, O(n))
    int extractMin() {
        if (v.empty()) return -1;
        int x = v[0];
        v.erase(v.begin());
        return x;
    }

    int size() {
        return v.size();
    }
};
