class Node {
    int data;     // node ki value
    Node left;    // left child ka reference (nahi ho to null)
    Node right;   // right child ka reference

    Node(int data) {
        this.data = data;
        left = right = null;
    }
}

class Main {
    public static void main(String[] args) {
        // Step 1: root banao
        Node root = new Node(1);

        // Step 2: children jodo → reference set karo
        root.left = new Node(2);
        root.right = new Node(3);

        // Step 3: 2 ka right child 5
        root.left.right = new Node(5);

        System.out.println("root: " + root.data);
        System.out.println("root.left: " + root.left.data + ", root.right: " + root.right.data);
        System.out.println("root.left.left: " + (root.left.left == null ? "null" : root.left.left.data));
        System.out.println("root.left.right: " + root.left.right.data);
    }
}
