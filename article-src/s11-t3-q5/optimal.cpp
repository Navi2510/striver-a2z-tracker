class MedianFinder {
    priority_queue<int> left;                               // max-heap: chhota half
    priority_queue<int, vector<int>, greater<int>> right;   // min-heap: bada half
public:
    void addNum(int num) {
        left.push(num);   // Step 1: pehle left me

        right.push(left.top());   // Step 2: left ka sabse bada right me (order theek)
        left.pop();

        if (right.size() > left.size()) {   // Step 3: size balance: left >= right
            left.push(right.top());
            right.pop();
        }
    }

    double findMedian() {
        if (left.size() > right.size()) return left.top();   // odd → left ka top
        return (left.top() + (double)right.top()) / 2.0;     // even → dono tops ka average
    }
};
