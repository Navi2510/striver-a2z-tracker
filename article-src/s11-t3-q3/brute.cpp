class KthLargest {
    int k;
    vector<int> v;

public:
    KthLargest(int k, vector<int> nums) : k(k), v(nums) {}

    int add(int val) {
        v.push_back(val);   // Step 1: list me jodo

        sort(v.rbegin(), v.rend());   // Step 2: bade se chhote sort

        return v[k - 1];   // Step 3: k-th
    }
};
