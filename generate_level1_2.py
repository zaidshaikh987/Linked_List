import os

def create_file(directory, filename, content):
    filepath = os.path.join(directory, filename)
    with open(filepath, 'w') as f:
        f.write(content)

boilerplate = """/**
 * Problem: {problem_name}
 * Pattern: {pattern_name}
 * 
 * Approach:
 * {approach}
 * 
 * Time Complexity: {tc}
 * Space Complexity: {sc}
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {{
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {{}}
    ListNode(int x) : val(x), next(nullptr) {{}}
    ListNode(int x, ListNode *next) : val(x), next(next) {{}}
}};

class Solution {{
public:
{solution}
}};
"""

level1_dir = "C:\\Users\\MD.ZAID SHAIKH\\Documents\\Linked_List\\02_Insertion"
level2_dir = "C:\\Users\\MD.ZAID SHAIKH\\Documents\\Linked_List\\03_Deletion"

# --- LEVEL 1: INSERTION ---

prob9 = boilerplate.format(
    problem_name="Insert at Beginning",
    pattern_name="Insertion",
    approach="Create a new node. Make its next point to the current head, then update head to this new node.",
    tc="O(1)",
    sc="O(1)",
    solution="    ListNode* insertAtBeginning(ListNode* head, int val) {\n        ListNode* newNode = new ListNode(val);\n        newNode->next = head;\n        return newNode;\n    }"
)
create_file(level1_dir, "09_Insert_at_Beginning.cpp", prob9)

prob10 = boilerplate.format(
    problem_name="Insert at End",
    pattern_name="Insertion",
    approach="If the list is empty, return the new node. Otherwise, traverse to the last node (where next is null) and point its next to the new node.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* insertAtEnd(ListNode* head, int val) {\n        ListNode* newNode = new ListNode(val);\n        if (head == nullptr) return newNode;\n        ListNode* curr = head;\n        while (curr->next != nullptr) {\n            curr = curr->next;\n        }\n        curr->next = newNode;\n        return head;\n    }"
)
create_file(level1_dir, "10_Insert_at_End.cpp", prob10)

prob11 = boilerplate.format(
    problem_name="Insert at Position K",
    pattern_name="Insertion",
    approach="If K=1, insert at beginning. Otherwise, traverse to the (K-1)th node, then insert the new node between (K-1)th and Kth node.",
    tc="O(K)",
    sc="O(1)",
    solution="    ListNode* insertAtPosition(ListNode* head, int val, int k) {\n        if (k == 1) {\n            ListNode* newNode = new ListNode(val);\n            newNode->next = head;\n            return newNode;\n        }\n        ListNode* curr = head;\n        for (int i = 1; i < k - 1 && curr != nullptr; ++i) {\n            curr = curr->next;\n        }\n        if (curr != nullptr) {\n            ListNode* newNode = new ListNode(val);\n            newNode->next = curr->next;\n            curr->next = newNode;\n        }\n        return head;\n    }"
)
create_file(level1_dir, "11_Insert_at_Position_K.cpp", prob11)

prob12 = boilerplate.format(
    problem_name="Insert After Given Value",
    pattern_name="Insertion",
    approach="Search for the node with the target value. If found, insert the new node right after it.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* insertAfterValue(ListNode* head, int target, int val) {\n        ListNode* curr = head;\n        while (curr != nullptr && curr->val != target) {\n            curr = curr->next;\n        }\n        if (curr != nullptr) {\n            ListNode* newNode = new ListNode(val);\n            newNode->next = curr->next;\n            curr->next = newNode;\n        }\n        return head;\n    }"
)
create_file(level1_dir, "12_Insert_After_Value.cpp", prob12)

prob13 = boilerplate.format(
    problem_name="Insert Before Given Value",
    pattern_name="Insertion",
    approach="If the target is at the head, insert at beginning. Otherwise, track the 'prev' node while searching. Insert between 'prev' and 'curr'.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* insertBeforeValue(ListNode* head, int target, int val) {\n        if (head == nullptr) return head;\n        if (head->val == target) {\n            ListNode* newNode = new ListNode(val);\n            newNode->next = head;\n            return newNode;\n        }\n        ListNode* prev = nullptr;\n        ListNode* curr = head;\n        while (curr != nullptr && curr->val != target) {\n            prev = curr;\n            curr = curr->next;\n        }\n        if (curr != nullptr) {\n            ListNode* newNode = new ListNode(val);\n            prev->next = newNode;\n            newNode->next = curr;\n        }\n        return head;\n    }"
)
create_file(level1_dir, "13_Insert_Before_Value.cpp", prob13)

# --- LEVEL 2: DELETION ---

prob14 = boilerplate.format(
    problem_name="Delete First Node",
    pattern_name="Deletion",
    approach="If list is empty, return null. Otherwise, save the head node, update head to head->next, and delete the saved node.",
    tc="O(1)",
    sc="O(1)",
    solution="    ListNode* deleteFirst(ListNode* head) {\n        if (head == nullptr) return nullptr;\n        ListNode* temp = head;\n        head = head->next;\n        delete temp;\n        return head;\n    }"
)
create_file(level2_dir, "14_Delete_First_Node.cpp", prob14)

prob15 = boilerplate.format(
    problem_name="Delete Last Node",
    pattern_name="Deletion",
    approach="If list has one or zero nodes, handle it. Otherwise, traverse to the second-to-last node, delete its next, and set its next to null.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* deleteLast(ListNode* head) {\n        if (head == nullptr) return nullptr;\n        if (head->next == nullptr) {\n            delete head;\n            return nullptr;\n        }\n        ListNode* curr = head;\n        while (curr->next->next != nullptr) {\n            curr = curr->next;\n        }\n        delete curr->next;\n        curr->next = nullptr;\n        return head;\n    }"
)
create_file(level2_dir, "15_Delete_Last_Node.cpp", prob15)

prob16 = boilerplate.format(
    problem_name="Delete Node at Position K",
    pattern_name="Deletion",
    approach="If K=1, delete head. Otherwise, traverse to (K-1)th node, skip the Kth node (curr->next = curr->next->next), and delete the Kth node.",
    tc="O(K)",
    sc="O(1)",
    solution="    ListNode* deleteAtPosition(ListNode* head, int k) {\n        if (head == nullptr) return nullptr;\n        if (k == 1) {\n            ListNode* temp = head;\n            head = head->next;\n            delete temp;\n            return head;\n        }\n        ListNode* curr = head;\n        for (int i = 1; i < k - 1 && curr != nullptr; ++i) {\n            curr = curr->next;\n        }\n        if (curr != nullptr && curr->next != nullptr) {\n            ListNode* nodeToDelete = curr->next;\n            curr->next = curr->next->next;\n            delete nodeToDelete;\n        }\n        return head;\n    }"
)
create_file(level2_dir, "16_Delete_Node_at_Position_K.cpp", prob16)

prob17 = boilerplate.format(
    problem_name="Delete Node by Value",
    pattern_name="Deletion",
    approach="If head holds the value, delete it. Otherwise, track 'prev' node, find the node, and link 'prev->next' to 'curr->next'.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* deleteByValue(ListNode* head, int val) {\n        if (head == nullptr) return nullptr;\n        if (head->val == val) {\n            ListNode* temp = head;\n            head = head->next;\n            delete temp;\n            return head;\n        }\n        ListNode* prev = head;\n        ListNode* curr = head->next;\n        while (curr != nullptr && curr->val != val) {\n            prev = curr;\n            curr = curr->next;\n        }\n        if (curr != nullptr) {\n            prev->next = curr->next;\n            delete curr;\n        }\n        return head;\n    }"
)
create_file(level2_dir, "17_Delete_Node_by_Value.cpp", prob17)

prob18 = boilerplate.format(
    problem_name="Delete All Occurrences",
    pattern_name="Deletion",
    approach="Use a dummy node to handle the case where the head itself needs to be deleted. Traverse and delete matching nodes, updating links appropriately.",
    tc="O(N)",
    sc="O(1)",
    solution="    ListNode* deleteAllOccurrences(ListNode* head, int val) {\n        ListNode* dummy = new ListNode(0);\n        dummy->next = head;\n        ListNode* curr = dummy;\n        while (curr->next != nullptr) {\n            if (curr->next->val == val) {\n                ListNode* temp = curr->next;\n                curr->next = curr->next->next;\n                delete temp;\n            } else {\n                curr = curr->next;\n            }\n        }\n        ListNode* newHead = dummy->next;\n        delete dummy;\n        return newHead;\n    }"
)
create_file(level2_dir, "18_Delete_All_Occurrences.cpp", prob18)

print("Levels 1 and 2 generated successfully!")
