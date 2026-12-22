struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteK(Node* head, int k) {
        Node* temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp->next; cnt++; }   // Step 1: k-th node tak
        Node* back = temp->prev;   // Step 2: aage aur peeche wale
        Node* front = temp->next;
        if (back == nullptr && front == nullptr) { delete temp; return nullptr; }   // akela node
        if (back == nullptr) { front->prev = nullptr; delete temp; return front; }   // head tha
        if (front == nullptr) { back->next = nullptr; delete temp; return head; }   // tail tha
        back->next = front;   // Step 3: dono taraf se temp ko bypass
        front->prev = back;
        delete temp;
        return head;
    }
};
