import java.util.*;

class MinHeap {
    private int[] a = new int[16];   // heap array: parent i, children 2i+1 aur 2i+2
    private int n = 0;               // kitne elements hain

    private void swap(int i, int j) {
        int t = a[i];
        a[i] = a[j];
        a[j] = t;
    }

    // Step 1: insert → end me daalo, phir upar chadhao (heapify up)
    public void insert(int x) {
        if (n == a.length) a = Arrays.copyOf(a, 2 * n);   // jagah khatam → double
        a[n] = x;
        int i = n++;
        while (i > 0 && a[(i - 1) / 2] > a[i]) {   // parent bada → swap karke upar
            swap(i, (i - 1) / 2);
            i = (i - 1) / 2;
        }
    }

    // Step 2: min hamesha root pe
    public int getMin() {
        return n == 0 ? -1 : a[0];
    }

    // Step 3: extract → root nikaalo, last ko root pe, neeche utaaro (heapify down)
    public int extractMin() {
        if (n == 0) return -1;
        int min = a[0];
        a[0] = a[--n];   // last element root pe
        int i = 0;
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, small = i;
            if (l < n && a[l] < a[small]) small = l;   // chhota child dhoondo
            if (r < n && a[r] < a[small]) small = r;
            if (small == i) break;   // dono children bade → sahi jagah
            swap(i, small);
            i = small;
        }
        return min;
    }

    public int size() {
        return n;
    }
}
