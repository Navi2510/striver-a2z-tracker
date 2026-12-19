struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    vector<pair<int,int>> findPairsWithGivenSum(Node* head, int target) {
        vector<pair<int,int>> ans;
        for (Node* a = head; a; a = a->next) {
            for (Node* b = a->next; b; b = b->next) {
                if (a->data + b->data == target) ans.push_back({a->data, b->data});
                if (a->data + b->data > target) break;   // sorted: later b only get bigger
            }
        }
        return ans;
    }
};
