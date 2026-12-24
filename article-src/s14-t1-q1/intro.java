import java.util.*;

class Node {
    int data;
    Node left, right;
    Node(int d) {
        data = d;
    }
}

class Main {
    // Step 1: insert → chhota left, bada right
    static Node insert(Node root, int x) {
        if (root == null) return new Node(x);
        if (x < root.data) root.left = insert(root.left, x);
        else root.right = insert(root.right, x);
        return root;
    }

    // Step 2: search → har step pe ek hi taraf jao
    static boolean search(Node root, int x) {
        while (root != null && root.data != x) root = x < root.data ? root.left : root.right;
        return root != null;
    }

    // Step 3: inorder of a BST = sorted order
    static void inorder(Node r, List<Integer> out) {
        if (r == null) return;
        inorder(r.left, out);
        out.add(r.data);
        inorder(r.right, out);
    }

    public static void main(String[] args) {
        Node root = null;
        for (int x : new int[] {8, 3, 10, 1, 6, 14, 4, 7}) root = insert(root, x);

        List<Integer> out = new ArrayList<>();
        inorder(root, out);
        System.out.println("inorder: " + out);
        System.out.println("search 6: " + search(root, 6));
        System.out.println("search 5: " + search(root, 5));
    }
}
