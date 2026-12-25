struct Node {
    int val;
    Node* next;
    Node* random;
    Node(int v) : val(v), next(nullptr), random(nullptr) {}
};

class Solution {
public:
    Node* copyRandomList(Node* head) {
        // Step 1: har original ke baad uski copy: A → A' → B → B'
        Node* temp = head;
        while (temp != nullptr) {
            Node* c = new Node(temp->val);
            c->next = temp->next;
            temp->next = c;
            temp = temp->next->next;
        }

        temp = head;
        while (temp != nullptr) {
            temp->next->random = temp->random ? temp->random->next : nullptr;   // Step 2: copy.random = original.random ki copy (uske baad wala node)
            temp = temp->next->next;
        }

        Node dummy(-1);   // Step 3: dono lists alag karo
        Node* res = &dummy;
        temp = head;
        while (temp != nullptr) {
            res->next = temp->next;   // copy answer me
            res = res->next;
            temp->next = temp->next->next;   // original list wapas
            temp = temp->next;
        }

        return dummy.next;
    }
};
