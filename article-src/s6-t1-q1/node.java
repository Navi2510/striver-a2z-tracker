class Node {
    int data;
    Node next;
    Node(int data) { this.data = data; this.next = null; }   // a fresh node points nowhere
}

public class Main {
    public static void main(String[] args) {
        Node n = new Node(5);
        System.out.println(n.data + " -> " + (n.next == null ? "null" : "node"));
    }
}
