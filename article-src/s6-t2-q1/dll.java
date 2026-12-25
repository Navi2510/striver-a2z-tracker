class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }   // next and prev start as null
}

public class Main {
    // array -> doubly linked list
    static Node convertArr2DLL(int[] arr) {
        Node head = new Node(arr[0]);
        Node back = head;   // last node built so far
        for (int i = 1; i < arr.length; i++) {
            Node temp = new Node(arr[i]);
            temp.prev = back;   // new node points back
            back.next = temp;   // old last points forward
            back = temp;
        }

        return head;
    }

    public static void main(String[] args) {
        Node head = convertArr2DLL(new int[] {1, 3, 5, 7});
        Node tail = head;
        StringBuilder f = new StringBuilder();
        Node temp = head;
        while (temp != null) {
            f.append(temp.data).append(" ");
            tail = temp;
            temp = temp.next;
        }

        StringBuilder b = new StringBuilder();
        temp = tail;
        while (temp != null) {
            b.append(temp.data).append(" ");
            temp = temp.prev;
        }
        System.out.println("forward:  " + f.toString().trim());
        System.out.println("backward: " + b.toString().trim());
    }
}
