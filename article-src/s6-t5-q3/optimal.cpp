struct Node {
    int data;
    Node* next;
    Node* child;
    Node(int d) : data(d), next(nullptr), child(nullptr) {}
};

class Solution {
public:
    Node* merge(Node* a, Node* b) {
        Node dummy(-1);   // merge: dummy se
        Node* t = &dummy;
        while (a && b) {
            if (a->data <= b->data) {   // chhota node child pe jodo
                t->child = a;
                a = a->child;
            } else {
                t->child = b;
                b = b->child;
            }

            t = t->child;
            t->next = nullptr;   // flatten list sirf child use kare
        }

        t->child = a ? a : b;   // bacha hua jodo
        return dummy.child;
    }

public:
    Node* flatten(Node* root) {
        if (root == nullptr || root->next == nullptr) return root;   // Step 1: base case: ek column

        Node* mergedRest = flatten(root->next);   // Step 2: right wale sab pehle flatten
        root->next = nullptr;                     // is column ka next kaato

        return merge(root, mergedRest);   // Step 3: is column ko merge karo
    }
};
