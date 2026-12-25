struct Node {
    int data;
    Node* next;
    Node* child;
    Node(int d) : data(d), next(nullptr), child(nullptr) {}
};

class Solution {
public:
    Node* flatten(Node* root) {
        vector<int> vals;
        Node* h = root;
        while (h != nullptr) {
            // Step 1: har value collect
            Node* c = h;
            while (c != nullptr) {
                vals.push_back(c->data);
                c = c->child;
            }
            h = h->next;
        }

        sort(vals.begin(), vals.end());   // Step 2: sort
        Node dummy(-1);
        Node* temp = &dummy;

        for (int v : vals) {   // Step 3: nayi child-list
            temp->child = new Node(v);
            temp = temp->child;
        }

        return dummy.child;
    }
};
