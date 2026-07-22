/**
 * Problem: Delete Node by Value
 * Pattern: Deletion
 * 
 * Approach:
 * If head holds the value, delete it. Otherwise, track 'prev' node, find the node, and link 'prev->next' to 'curr->next'.
 * 
 * Time Complexity: O(N)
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
    ListNode* deleteByValue(ListNode* head, int val) {
        if (head == nullptr) return nullptr;
        if (head->val == val) {
            ListNode* temp = head;
            head = head->next;
            delete temp;
            return head;
        }
        ListNode* prev = head;
        ListNode* curr = head->next;
        while (curr != nullptr && curr->val != val) {
            prev = curr;
            curr = curr->next;
        }
        if (curr != nullptr) {
            prev->next = curr->next;
            delete curr;
        }
        return head;
    }
};
