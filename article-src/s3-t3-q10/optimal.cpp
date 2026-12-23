class Solution {
    long long merge(vector<int>& arr, int low, int mid, int high) {
        vector<int> temp;
        int left = low, right = mid + 1;
        long long cnt = 0;
        while (left <= mid && right <= high) {
            if (arr[left] <= arr[right])
                temp.push_back(arr[left++]);   // merge: left chhota → koi pair nahi
            else {
                cnt += (mid - left + 1);   // left[left..mid] sab arr[right] se bade → ek saath count
                temp.push_back(arr[right++]);
            }
        }
        while (left <= mid) temp.push_back(arr[left++]);
        while (right <= high) temp.push_back(arr[right++]);
        for (int i = low; i <= high; i++) arr[i] = temp[i - low];
        return cnt;
    }

    long long mergeSort(vector<int>& arr, int low, int high) {
        if (low >= high) return 0;   // Step 1: base case: 1 element → 0
        int mid = (low + high) / 2;

        long long cnt = mergeSort(arr, low, mid);   // Step 2: left half ke andar ke inversions
        cnt += mergeSort(arr, mid + 1, high);       // right half ke andar ke

        cnt += merge(arr, low, mid, high);   // Step 3: dono halves ke beech ke (merge karte waqt)
        return cnt;
    }

public:
    long long numberOfInversions(vector<int>& a) {
        vector<int> arr = a;   // copy pe kaam, input disturb na ho
        return mergeSort(arr, 0, (int)arr.size() - 1);
    }
};
