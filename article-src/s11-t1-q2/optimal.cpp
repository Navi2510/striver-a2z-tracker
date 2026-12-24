class MinHeap {
    vector<int> a;   // heap array: parent i, children 2i+1 aur 2i+2
public:
    // Step 1: insert → end me daalo, phir upar chadhao (heapify up)
    void insert(int x) {
        a.push_back(x);
        int i = a.size() - 1;
        while (i > 0 && a[(i - 1) / 2] > a[i]) {   // parent bada → swap karke upar
            swap(a[i], a[(i - 1) / 2]);
            i = (i - 1) / 2;
        }
    }

    // Step 2: min hamesha root pe
    int getMin() {
        return a.empty() ? -1 : a[0];
    }

    // Step 3: extract → root nikaalo, last ko root pe, neeche utaaro (heapify down)
    int extractMin() {
        if (a.empty()) return -1;
        int mn = a[0];
        a[0] = a.back();   // last element root pe
        a.pop_back();
        int n = a.size(), i = 0;
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, small = i;
            if (l < n && a[l] < a[small]) small = l;   // chhota child dhoondo
            if (r < n && a[r] < a[small]) small = r;
            if (small == i) break;   // dono children bade → sahi jagah
            swap(a[i], a[small]);
            i = small;
        }
        return mn;
    }

    int size() {
        return a.size();
    }
};
