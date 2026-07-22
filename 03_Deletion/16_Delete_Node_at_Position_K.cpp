/**
 * Problem: Delete Node at Position K
 * Pattern: Deletion
 * 
 * Approach:
 * If K=1, delete head. Otherwise, traverse to (K-1)th node, skip the Kth node (curr->next = curr->next->next), and delete the Kth node.
 * 
 * Time Complexity: O(K)
 * Space Complexity: O(1)
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

class Solution {
public:
    ListNode* deleteAtPosition(ListNode* head, int k) {
        if (head == nullptr) return nullptr;
        if (k == 1) {
            ListNode* temp = head;
            head = head->next;
            delete temp;
            return head;
        }
        ListNode* curr = head;
        for (int i = 1; i < k - 1 && curr != nullptr; ++i) {
            curr = curr->next;
        }
        if (curr != nullptr && curr->next != nullptr) {
            ListNode* nodeToDelete = curr->next;
            curr->next = curr->next->next;
            delete nodeToDelete;
        }
        return head;
    }
};
