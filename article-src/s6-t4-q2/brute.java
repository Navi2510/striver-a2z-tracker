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

        Node a = head;   // Step 1: har pair (a, b)
        while (a != null) {
            Node b = a.next;
            while (b != null) {
                // sum mila → pair
                if (a.data + b.data == target) ans.add(Arrays.asList(a.data, b.data));
                if (a.data + b.data > target) break;   // sorted: aage aur bade → stop
                b = b.next;
            }
            a = a.next;
        }

        return ans;
    }
}
