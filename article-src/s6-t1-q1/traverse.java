class Node {
    int data;
    Node next;
    Node(int data) { this.data = data; }
}

public class Main {
    public static void main(String[] args) {
        Node head = new Node(2);
        head.next = new Node(5);
        head.next.next = new Node(8);
        head.next.next.next = new Node(7);
        StringBuilder sb = new StringBuilder();
        Node temp = head;                      // never move head itself
        while (temp != null) {
            sb.append(temp.data).append(" ");
            temp = temp.next;
        }
        System.out.println(sb.toString().trim());
    }
}
