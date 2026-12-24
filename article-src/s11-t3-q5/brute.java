import java.util.*;

class MedianFinder {
    private List<Integer> list = new ArrayList<>();   // hamesha sorted

    public void addNum(int num) {
        int lo = 0, hi = list.size();

        while (lo < hi) {   // Step 1: binary search se jagah
            int mid = (lo + hi) / 2;
            if (list.get(mid) < num) lo = mid + 1;
            else hi = mid;
        }

        list.add(lo, num);   // Step 2: wahan daalo (shift O(n))
    }

    public double findMedian() {
        int n = list.size();

        if (n % 2 == 1) return list.get(n / 2);                 // Step 3: odd → beech wala
        return (list.get(n / 2 - 1) + list.get(n / 2)) / 2.0;   // even → do ka average
    }
}
