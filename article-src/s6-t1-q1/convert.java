class Node {
    int data;
    Node next;
    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static Node arrayToList(int[] arr) {
        Node head = new Node(arr[0]);
        Node mover = head;   // last node built so far
        for (int i = 1; i < arr.length; i++) {
            mover.next = new Node(arr[i]);   // link a new node
            mover = mover.next;              // move to it
        }

        return head;
    }

    public static void main(String[] args) {
        Node head = arrayToList(new int[] {2, 5, 8, 7});
        StringBuilder sb = new StringBuilder();
        Node temp = head;
        while (temp != null) {
            sb.append(temp.data).append(" -> ");
            temp = temp.next;
        }
        System.out.println(sb + "null");
    }
}
