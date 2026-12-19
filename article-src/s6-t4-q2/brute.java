import java.util.*;
class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public List<List<Integer>> findPairsWithGivenSum(Node head, int target) {
        List<List<Integer>> ans = new ArrayList<>();
        for (Node a = head; a != null; a = a.next) {
            for (Node b = a.next; b != null; b = b.next) {
                if (a.data + b.data == target) ans.add(Arrays.asList(a.data, b.data));
                if (a.data + b.data > target) break;   // sorted: later b only get bigger
            }
        }
        return ans;
    }
}
