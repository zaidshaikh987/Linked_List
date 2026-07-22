/**
 * Problem: Delete Last Node
 * Pattern: Deletion
 * 
 * Approach:
 * If list has one or zero nodes, handle it. Otherwise, traverse to the second-to-last node, delete its next, and set its next to null.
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
    ListNode* deleteLast(ListNode* head) {
        if (head == nullptr) return nullptr;
        if (head->next == nullptr) {
            delete head;
            return nullptr;
        }
        ListNode* curr = head;
        while (curr->next->next != nullptr) {
            curr = curr->next;
        }
        delete curr->next;
        curr->next = nullptr;
        return head;
    }
};
