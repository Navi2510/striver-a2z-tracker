struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* insertBeforeK(Node* head, int val, int k) {
        if (k == 1) {   // k = 1 → head se pehle
            Node* node = new Node(val);
            node->next = head;
            if (head != nullptr) head->prev = node;
            return node;
        }

        Node* temp = head;
        int cnt = 1;

        while (cnt < k) {   // Step 1: k-th node tak
            temp = temp->next;
            cnt++;
        }

        Node* back = temp->prev;   // Step 2: uske pehle wala
        Node* node = new Node(val);

        node->prev = back;   // Step 3: naye node ke links
        node->next = temp;

        back->next = node;   // Step 4: neighbours update
        temp->prev = node;
        return head;
    }
};
