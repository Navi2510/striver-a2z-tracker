class MedianFinder {
    vector<int> v;   // hamesha sorted
public:
    void addNum(int num) {
        v.insert(lower_bound(v.begin(), v.end(), num), num);   // Step 1+2: binary search se jagah, wahan daalo
    }

    double findMedian() {
        int n = v.size();

        if (n % 2 == 1) return v[n / 2];                  // Step 3: odd → beech wala
        return (v[n / 2 - 1] + (double)v[n / 2]) / 2.0;   // even → do ka average
    }
};
