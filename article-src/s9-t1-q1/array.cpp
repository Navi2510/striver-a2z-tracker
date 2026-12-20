class ArrayStack {
    vector<int> arr;
    int topIdx = -1;                               // index of the top element, -1 = empty
public:
    ArrayStack(int capacity) : arr(capacity) {}

    void push(int x) {
        if (topIdx == (int)arr.size() - 1) {       // full -> overflow
            cout << "Stack Overflow\n";
            return;
        }
        arr[++topIdx] = x;                         // move top up, then store
    }
    int pop() {
        if (topIdx == -1) return -1;               // underflow
        return arr[topIdx--];                      // read, then move top down
    }
    int top() { return topIdx == -1 ? -1 : arr[topIdx]; }
    bool isEmpty() { return topIdx == -1; }
    int size() { return topIdx + 1; }
};
