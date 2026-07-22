# Linked List Intuition Roadmap

Welcome to the ultimate Linked List Intuition Roadmap! This repository contains 60 curated problems to help you build intuition from basic node manipulation to hard interview questions. The goal is not memorization, but mastering pointers, connections, and patterns.

---

## 🧠 Linked List Basics & OOPs Concepts

### 1. What is a Linked List?
A Linked List is a linear data structure where elements are not stored in contiguous memory locations. Instead, each element is an object called a **Node**, which contains two parts:
1. **Data:** The value stored in the node.
2. **Next Pointer:** A reference (or pointer) to the next node in the sequence.

### 2. Node Structure & Constructor (C++)
In C++, a node is typically defined using a `struct` or `class`. Here is the standard representation:

```cpp
struct ListNode {
    int val;           // Data stored in the node
    ListNode *next;    // Pointer to the next node in the list
    
    // Default constructor
    ListNode() : val(0), next(nullptr) {}
    
    // Constructor with value
    ListNode(int x) : val(x), next(nullptr) {}
    
    // Constructor with value and next pointer
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};
```
*Tip: Using constructors makes it very easy to initialize new nodes quickly: `ListNode* newNode = new ListNode(5);`*

### 3. Pointers and Function Passing
When working with Linked Lists, you are constantly passing pointers.
- **Pass by Value (`ListNode* head`)**: Modifying `head` inside the function won't change the original `head` pointer in the caller, but modifying `head->next` WILL affect the actual list nodes. Usually, we return the new head if it might change.
- **Pass by Reference (`ListNode*& head`)**: Sometimes used when you want to modify the actual head pointer without returning it, though returning the new head is the cleaner standard practice.

---

## 🛠️ General Solution Template

For almost all Linked List problems, you will use a similar template. We use a `curr` (current) pointer to traverse the list without losing the `head`.

```cpp
class Solution {
public:
    ListNode* solve(ListNode* head) {
        // 1. Edge Case Check
        if (head == nullptr || head->next == nullptr) return head;
        
        // 2. Dummy Node (Useful if the head itself might be removed/changed)
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        
        // 3. Traversal Pointer
        ListNode* curr = head; // or dummy
        
        // 4. Processing Loop
        while (curr != nullptr) {
            // Do something with curr
            curr = curr->next;
        }
        
        // 5. Cleanup and Return
        ListNode* newHead = dummy->next;
        delete dummy;
        return newHead;
    }
};
```

---

## 🚀 The Levels & Approaches

### LEVEL 0 — NODE + POINTER CONTROL
**Goal:** Become comfortable with node traversal, pointer movement (`curr = curr->next`), and NULL checking.
- 01. Print Linked List
- 02. Count Nodes
- 03. Sum of Nodes
- 04. Find Maximum Node
- 05. Find Minimum Node
- 06. Search Element
- 07. Count Occurrences
- 08. Print Reverse (without changing list)

### LEVEL 1 — INSERTION MASTERY
**Goal:** Learn how to safely create new nodes and rewire the `next` pointers to slot them in.
- 09. Insert at Beginning *(Important: update head)*
- 10. Insert at End
- 11. Insert at Position K
- 12. Insert After Given Value
- 13. Insert Before Given Value *(Important: track `prev` node)*

### LEVEL 2 — DELETION MASTERY
**Goal:** Learn to safely break links and free memory without causing segmentation faults.
- 14. Delete First Node
- 15. Delete Last Node
- 16. Delete Node at Position K
- 17. Delete Node by Value
- 18. Delete All Occurrences

### LEVEL 3 — POINTER MANIPULATION
**Goal:** Become dangerous with pointers. This level teaches you to rewire multiple nodes at once.
**Approach:** Often requires three pointers (`prev`, `curr`, `next`) to avoid losing the rest of the list when reversing links.
- 19. Reverse Linked List *(CRITICAL)*
- 20. Reverse First K Nodes
- 21. Reverse Between Positions L and R
- 22. Swap Adjacent Nodes
- 23. Pairwise Swap
- 24. Rotate Linked List

### LEVEL 4 — FAST/SLOW POINTERS
**Goal:** Master movement at different speeds.
**Approach:** A `slow` pointer moves 1 step, a `fast` pointer moves 2 steps. Used to find middles or detect cycles.
- 25. Find Middle Node
- 26. Find Length Using Slow/Fast Insight
- 27. Find Nth Node From End
- 28. Remove Nth Node From End
- 29. Detect Cycle *(Floyd's Cycle Detection)*
- 30. Find Start of Cycle
- 31. Length of Cycle

### LEVEL 5 — MULTIPLE LIST THINKING
**Goal:** Work with two linked lists simultaneously.
**Approach:** Traverse both using separate pointers. Handle cases where one list is longer than the other.
- 32. Merge Two Sorted Lists
- 33. Intersection of Two Lists
- 34. Union of Two Lists
- 35. Compare Two Lists
- 36. Add Two Numbers

### LEVEL 6 — LINKED LIST + HASHMAP
**Goal:** Remember nodes to avoid duplicate work.
**Approach:** Use `std::unordered_map` or `std::unordered_set` to store nodes or values for O(1) lookups.
- 37. Remove Duplicates (Unsorted)
- 38. First Unique Node
- 39. Copy List with Random Pointer

### LEVEL 7 — RECURSION INTUITION
**Goal:** Recursive linked list thinking.
**Approach:** Trust the recursive leap of faith. Process the rest of the list, then connect the result to the current node.
- 40. Recursive Traversal
- 41. Recursive Reverse
- 42. Recursive Search
- 43. Recursive Length
- 44. Recursive Merge

### LEVEL 8 — ADVANCED LINKED LIST PATTERNS
**Goal:** Interview-level mastery combining previous concepts.
**Approach:** Combine Fast/Slow pointers with Reversal and Merging.
- 45. Palindrome Linked List
- 46. Reorder List
- 47. Odd Even Linked List
- 48. Sort Linked List
- 49. Partition List Around X
- 50. Flatten Linked List

### LEVEL 9 — HARD INTERVIEW LINKED LISTS
**Goal:** Top company level questions.
**Approach:** Careful modularization of your code. Build helpers (like `reverseK` or `addToCache`).
- 51. Reverse Nodes in K Group
- 52. Rotate Right by K
- 53. Swap Kth From Beginning and End
- 54. Segregate Even and Odd Nodes
- 55. Clone Complex Linked List
- 56. LRU Cache *(HashMap + Doubly Linked List)*
- 57. LFU Cache
- 58. Design Browser History
- 59. Design Music Playlist
- 60. Design Text Editor Cursor

---

## 💡 Tips & Tricks (The Big Secret)

If you truly master these core problems, 70–80% of placement Linked List questions will just feel like variations of what you already know:
1. **Reverse Linked List**
2. **Middle Node**
3. **Detect Cycle**
4. **Merge Two Sorted Lists**
5. **Remove Nth From End**
6. **Palindrome Linked List**
7. **Reverse K Group**

### Golden Rules:
- **Never lose the Head:** Always assign `ListNode* curr = head;` before traversing.
- **The Dummy Node:** Whenever you suspect the `head` node itself might change (e.g., insertion at the beginning, deletion of the head), create a `dummy` node (`dummy->next = head;`) and return `dummy->next`. It saves you from writing multiple `if (head == nullptr)` edge cases!
- **Break before you build:** When rewiring nodes, make sure you save the `next` node in a temporary pointer before breaking the connection.
