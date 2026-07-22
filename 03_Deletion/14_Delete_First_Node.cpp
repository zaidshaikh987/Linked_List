/**
 * Problem: Delete First Node
 * Pattern: Deletion
 * 
 * Approach:
 * If list is empty, return null. Otherwise, save the head node, update head to head->next, and delete the saved node.
 * 
 * Time Complexity: O(1)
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
    ListNode* deleteFirst(ListNode* head) {
        if (head == nullptr) return nullptr;
        ListNode* temp = head;
        head = head->next;
        delete temp;
        return head;
    }
};
