struct Node {
    int data;
    Node* next;
    Node* child;
    Node(int d) : data(d), next(nullptr), child(nullptr) {}
};

class Solution {
public:
    // merge two sorted child-lists into one sorted child-list
    Node* merge(Node* a, Node* b) {
        Node dummy(-1);
        Node* t = &dummy;
        while (a && b) {
            if (a->data <= b->data) { t->child = a; a = a->child; }
            else { t->child = b; b = b->child; }
            t = t->child;
            t->next = nullptr;                    // flattened list uses only child
        }
        t->child = a ? a : b;
        return dummy.child;
    }
public:
    Node* flatten(Node* root) {
        if (root == nullptr || root->next == nullptr) return root;
        Node* mergedRest = flatten(root->next);   // flatten everything to the right first
        root->next = nullptr;
        return merge(root, mergedRest);           // then merge this column into it
    }
};
