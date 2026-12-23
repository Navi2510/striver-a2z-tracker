class ArrayQueue {
    vector<int> arr;
    int start = 0, end = 0, cnt = 0;   // start = front, end = agla khaali slot
public:
    ArrayQueue(int capacity) : arr(capacity) {}

    void push(int x) {
        if (cnt == (int)arr.size()) {   // push: full → overflow
            cout << "Queue Overflow\n";
            return;
        }

        arr[end] = x;                   // end pe rakho
        end = (end + 1) % arr.size();   // wrap around (circular)
        cnt++;
    }

    int pop() {
        if (cnt == 0) return -1;   // pop: khaali → -1
        int x = arr[start];
        start = (start + 1) % arr.size();   // front aage, wrap
        cnt--;
        return x;
    }

    int front() {
        return cnt == 0 ? -1 : arr[start];
    }
    bool isEmpty() {
        return cnt == 0;
    }
    int size() {
        return cnt;
    }
};
