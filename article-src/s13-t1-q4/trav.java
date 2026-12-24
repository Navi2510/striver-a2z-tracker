import java.util.*;

class Node {
    int data;
    Node left, right;
    Node(int d) {
        data = d;
    }
}

class Main {
    // Step 1: preorder → Root, Left, Right
    static void pre(Node r, List<Integer> out) {
        if (r == null) return;
        out.add(r.data);
        pre(r.left, out);
        pre(r.right, out);
    }

    // Step 2: inorder → Left, Root, Right
    static void in(Node r, List<Integer> out) {
        if (r == null) return;
        in(r.left, out);
        out.add(r.data);
        in(r.right, out);
    }

    // Step 3: postorder → Left, Right, Root
    static void post(Node r, List<Integer> out) {
        if (r == null) return;
        post(r.left, out);
        post(r.right, out);
        out.add(r.data);
    }

    // Step 4: level order → queue se level by level
    static List<Integer> level(Node r) {
        List<Integer> out = new ArrayList<>();
        Queue<Node> q = new LinkedList<>();
        q.add(r);
        while (!q.isEmpty()) {
            Node n = q.poll();
            out.add(n.data);
            if (n.left != null) q.add(n.left);
            if (n.right != null) q.add(n.right);
        }
        return out;
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);
        root.left.right = new Node(5);
        root.right.right = new Node(6);

        List<Integer> a = new ArrayList<>(), b = new ArrayList<>(), c = new ArrayList<>();
        pre(root, a);
        in(root, b);
        post(root, c);
        System.out.println("preorder: " + a);
        System.out.println("inorder: " + b);
        System.out.println("postorder: " + c);
        System.out.println("level order: " + level(root));
    }
}
