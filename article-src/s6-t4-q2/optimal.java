import java.util.*;
class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public List<List<Integer>> findPairsWithGivenSum(Node head, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        if (head == null) return ans;
        Node left = head, right = head;

        while (right.next != null) right = right.next;   // Step 1: right ko tail pe

        while (left.data < right.data) {   // Step 2: cross hone tak
            int sum = left.data + right.data;
            if (sum == target) {   // mila → dono andar
                ans.add(Arrays.asList(left.data, right.data));
                left = left.next;
                right = right.prev;
            } else if (sum < target)
                left = left.next;   // kam → left aage
            else
                right = right.prev;   // zyada → right peeche
        }

        return ans;
    }
}
