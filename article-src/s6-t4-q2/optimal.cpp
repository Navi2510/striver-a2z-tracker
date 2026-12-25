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
        if (head == nullptr) return ans;
        Node* left = head;
        Node* right = head;

        while (right->next != nullptr) right = right->next;   // Step 1: right ko tail pe

        while (left->data < right->data) {   // Step 2: cross hone tak
            int sum = left->data + right->data;
            if (sum == target) {   // mila → dono andar
                ans.push_back({left->data, right->data});
                left = left->next;
                right = right->prev;
            } else if (sum < target)
                left = left->next;   // kam → left aage
            else
                right = right->prev;   // zyada → right peeche
        }

        return ans;
    }
};
