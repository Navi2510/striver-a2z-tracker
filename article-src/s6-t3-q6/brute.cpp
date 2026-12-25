struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int lengthOfLoop(ListNode* head) {
        unordered_map<ListNode*, int> firstSeen;   // node → pehli baar kis step pe
        int timer = 1;
        ListNode* temp = head;
        while (temp != nullptr) {
            if (firstSeen.count(temp)) return timer - firstSeen[temp];   // Step 1: dobara mila → steps ka farak = loop length
            firstSeen[temp] = timer;                                     // pehli baar → step save
            temp = temp->next;
            timer++;
        }

        return 0;
    }
};
