/**
 * Problem: Insert Before Given Value
 * Pattern: Insertion
 * 
 * Approach:
 * If the target is at the head, insert at beginning. Otherwise, track the 'prev' node while searching. Insert between 'prev' and 'curr'.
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
    ListNode* insertBeforeValue(ListNode* head, int target, int val) {
        if (head == nullptr) return head;
        if (head->val == target) {
            ListNode* newNode = new ListNode(val);
            newNode->next = head;
            return newNode;
        }
        ListNode* prev = nullptr;
        ListNode* curr = head;
        while (curr != nullptr && curr->val != target) {
            prev = curr;
            curr = curr->next;
        }
        if (curr != nullptr) {
            ListNode* newNode = new ListNode(val);
            prev->next = newNode;
            newNode->next = curr;
        }
        return head;
    }
};
