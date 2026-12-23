class ArrayStack {
    vector<int> arr;
    int topIdx = -1;   // top ka index, -1 = khaali
public:
    ArrayStack(int capacity) : arr(capacity) {}

    void push(int x) {
        if (topIdx == (int)arr.size() - 1) {   // push: full → overflow
            cout << "Stack Overflow\n";
            return;
        }

        arr[++topIdx] = x;   // top upar, phir rakho: [5] → [5,8]
    }

    int pop() {
        if (topIdx == -1) return -1;   // pop: khaali → -1
        return arr[topIdx--];          // padho, phir top neeche
    }

    int top() {
        return topIdx == -1 ? -1 : arr[topIdx];
    }
    bool isEmpty() {
        return topIdx == -1;
    }
    int size() {
        return topIdx + 1;
    }
};
