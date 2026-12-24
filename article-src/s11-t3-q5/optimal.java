import java.util.*;

class MedianFinder {
    private PriorityQueue<Integer> left = new PriorityQueue<>(Collections.reverseOrder());   // max-heap: chhota half
    private PriorityQueue<Integer> right = new PriorityQueue<>();                            // min-heap: bada half

    public void addNum(int num) {
        left.add(num);   // Step 1: pehle left me

        right.add(left.poll());   // Step 2: left ka sabse bada right me (order theek)

        if (right.size() > left.size()) left.add(right.poll());   // Step 3: size balance: left >= right
    }

    public double findMedian() {
        if (left.size() > right.size()) return left.peek();   // odd → left ka top
        return (left.peek() + (double) right.peek()) / 2.0;   // even → dono tops ka average
    }
}
