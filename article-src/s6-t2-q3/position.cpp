struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    // delete the k-th node (1-based, 1 <= k <= length)
    Node* deleteK(Node* head, int k) {
        Node* temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp->next; cnt++; }   // temp = k-th node
        Node* back = temp->prev;
        Node* front = temp->next;
        if (back == nullptr && front == nullptr) { delete temp; return nullptr; }   // only node
        if (back == nullptr) { front->prev = nullptr; delete temp; return front; }  // it was the head
        if (front == nullptr) { back->next = nullptr; delete temp; return head; }   // it was the tail
        back->next = front;                       // bypass temp in both directions
        front->prev = back;
        delete temp;
        return head;
    }
};
