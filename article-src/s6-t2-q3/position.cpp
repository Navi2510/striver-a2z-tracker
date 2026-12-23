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

        while (cnt < k) {   // Step 1: k-th node tak
            temp = temp->next;
            cnt++;
        }

        Node* back = temp->prev;   // Step 2: aage aur peeche wale
        Node* front = temp->next;
        if (back == nullptr && front == nullptr) {   // akela node
            delete temp;
            return nullptr;
        }

        if (back == nullptr) {   // head tha
            front->prev = nullptr;
            delete temp;
            return front;
        }

        if (front == nullptr) {   // tail tha
            back->next = nullptr;
            delete temp;
            return head;
        }

        back->next = front;   // Step 3: dono taraf se temp ko bypass
        front->prev = back;
        delete temp;
        return head;
    }
};
