class Node {
    int data;
    Node left, right;
    Node(int d) {
        data = d;
    }
}

class Main {
    // Step 2: nodes gino → har node 1 + left ke + right ke
    static int count(Node r) {
        if (r == null) return 0;
        return 1 + count(r.left) + count(r.right);
    }

    // Step 3: leaf = jiska koi child nahi
    static int leaves(Node r) {
        if (r == null) return 0;
        if (r.left == null && r.right == null) return 1;
        return leaves(r.left) + leaves(r.right);
    }

    // Step 4: height = root se sabse door leaf tak levels
    static int height(Node r) {
        if (r == null) return 0;
        return 1 + Math.max(height(r.left), height(r.right));
    }

    public static void main(String[] args) {
        // Step 1: tree banao →      1
        //                          / \
        //                         2   3
        //                        / \
        //                       4   5
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);
        root.left.right = new Node(5);

        System.out.println("nodes: " + count(root));
        System.out.println("leaves: " + leaves(root));
        System.out.println("height: " + height(root));
    }
}
