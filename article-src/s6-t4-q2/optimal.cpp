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
        if (head == nullptr) return ans;
        Node* left = head;
        Node* right = head;
        while (right->next) right = right->next;  // right = tail
        while (left->data < right->data) {        // pointers have not crossed
            int sum = left->data + right->data;
            if (sum == target) {
                ans.push_back({left->data, right->data});
                left = left->next;
                right = right->prev;
            } else if (sum < target) left = left->next;   // need a bigger sum
            else right = right->prev;                     // need a smaller sum
        }
        return ans;
    }
};
