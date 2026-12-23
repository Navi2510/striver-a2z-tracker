class Solution {
    int countPairs(vector<int>& arr, int low, int mid, int high) {
        int right = mid + 1, cnt = 0;
        for (int i = low; i <= mid; i++) {   // countPairs: left ki har value (dono halves sorted)
            // right pointer aage jab tak arr[i] > 2*arr[right]
            while (right <= high && (long long)arr[i] > 2LL * arr[right]) right++;
            cnt += (right - (mid + 1));   // arr[mid+1..right-1] sab arr[i] ke saath pair
        }

        return cnt;
    }

    void merge(vector<int>& arr, int low, int mid, int high) {
        vector<int> temp;
        int left = low, right = mid + 1;
        while (left <= mid && right <= high) {
            if (arr[left] <= arr[right])
                temp.push_back(arr[left++]);
            else
                temp.push_back(arr[right++]);
        }
        while (left <= mid) temp.push_back(arr[left++]);
        while (right <= high) temp.push_back(arr[right++]);
        for (int i = low; i <= high; i++) arr[i] = temp[i - low];
    }

    int mergeSort(vector<int>& arr, int low, int high) {
        if (low >= high) return 0;   // Step 1: base case
        int mid = (low + high) / 2;

        int cnt = mergeSort(arr, low, mid);   // Step 2: dono halves ke andar ke pairs
        cnt += mergeSort(arr, mid + 1, high);

        cnt += countPairs(arr, low, mid, high);   // Step 3: beech ke pairs, merge se PEHLE gino

        merge(arr, low, mid, high);   // Step 4: phir merge
        return cnt;
    }

public:
    int reversePairs(vector<int>& nums) {
        vector<int> arr = nums;
        return mergeSort(arr, 0, (int)arr.size() - 1);
    }
};
