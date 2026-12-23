class Solution {
    public void selectionSort(int[] arr) {
        int n = arr.length;

        for (int i = 0; i < n - 1; i++) {   // Step 1: har slot i ke liye (last apne aap sahi)
            int mini = i;                   // abhi tak sabse chhota = slot i

            for (int j = i + 1; j < n; j++) {       // Step 2: baaki array me sabse chhota dhoondo
                if (arr[j] < arr[mini]) mini = j;   // aur chhota mila → index yaad rakho
            }

            int t = arr[i];   // Step 3: sabse chhote ko slot i pe swap: 9 ↔ 13
            arr[i] = arr[mini];
            arr[mini] = t;
        }
    }
}
