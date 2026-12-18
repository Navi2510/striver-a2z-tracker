class Solution {
    void merge(vector<int>& arr, int low, int mid, int high) {
        vector<int> temp;
        int left = low, right = mid + 1;
        while (left <= mid && right <= high) {    // pick the smaller head
            if (arr[left] <= arr[right]) temp.push_back(arr[left++]);
            else temp.push_back(arr[right++]);
        }
        while (left <= mid) temp.push_back(arr[left++]);
        while (right <= high) temp.push_back(arr[right++]);
        for (int i = low; i <= high; i++) {
            arr[i] = temp[i - low];               // copy back
        }
    }

    void sort(vector<int>& arr, int low, int high) {
        if (low >= high) return;                  // 0 or 1 element: sorted
        int mid = (low + high) / 2;
        sort(arr, low, mid);                      // sort left half
        sort(arr, mid + 1, high);                 // sort right half
        merge(arr, low, mid, high);               // merge the two sorted halves
    }
public:
    void mergeSort(vector<int>& arr) {
        sort(arr, 0, (int)arr.size() - 1);
    }
};
