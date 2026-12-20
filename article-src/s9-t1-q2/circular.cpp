class ArrayQueue {
    vector<int> arr;
    int start = 0, end = 0, cnt = 0;               // start = front index, end = next free slot
public:
    ArrayQueue(int capacity) : arr(capacity) {}

    void push(int x) {
        if (cnt == (int)arr.size()) {
            cout << "Queue Overflow\n";
            return;
        }
        arr[end] = x;
        end = (end + 1) % arr.size();              // wrap around
        cnt++;
    }
    int pop() {
        if (cnt == 0) return -1;
        int x = arr[start];
        start = (start + 1) % arr.size();          // wrap around
        cnt--;
        return x;
    }
    int front() { return cnt == 0 ? -1 : arr[start]; }
    bool isEmpty() { return cnt == 0; }
    int size() { return cnt; }
};
