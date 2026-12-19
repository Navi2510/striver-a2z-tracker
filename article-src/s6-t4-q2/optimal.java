import java.util.*;
class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public List<List<Integer>> findPairsWithGivenSum(Node head, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        if (head == null) return ans;
        Node left = head, right = head;
        while (right.next != null) right = right.next;   // right = tail
        while (left.data < right.data) {          // pointers have not crossed
            int sum = left.data + right.data;
            if (sum == target) {
                ans.add(Arrays.asList(left.data, right.data));
                left = left.next;
                right = right.prev;
            } else if (sum < target) left = left.next;    // need a bigger sum
            else right = right.prev;                      // need a smaller sum
        }
        return ans;
    }
}
