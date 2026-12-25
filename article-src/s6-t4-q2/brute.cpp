struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    vector<pair<int, int>> findPairsWithGivenSum(Node* head, int target) {
        vector<pair<int, int>> ans;

        Node* a = head;   // Step 1: har pair (a, b)
        while (a != nullptr) {
            Node* b = a->next;
            while (b != nullptr) {
                // sum mila → pair
                if (a->data + b->data == target) ans.push_back({a->data, b->data});
                if (a->data + b->data > target) break;   // sorted: aage aur bade → stop
                b = b->next;
            }
            a = a->next;
        }

        return ans;
    }
};
