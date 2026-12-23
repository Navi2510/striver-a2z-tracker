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
        for (Node* t = head; t; t = t->next->next) {
            Node* c = new Node(t->val);
            c->next = t->next;
            t->next = c;
        }

        for (Node* t = head; t; t = t->next->next)

            t->next->random = t->random ? t->random->next : nullptr;   // Step 2: copy.random = original.random ki copy (uske baad wala node)

        Node dummy(-1);   // Step 3: dono lists alag karo
        Node* res = &dummy;
        for (Node* t = head; t; t = t->next) {
            res->next = t->next;   // copy answer me
            res = res->next;
            t->next = t->next->next;   // original list wapas
        }

        return dummy.next;
    }
};
