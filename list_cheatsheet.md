# 🐍 Python Lists: Short Notes

> **One-line memory:** A list is an **ordered**, **changeable** box that can hold **anything** (including duplicates).
> **Remember "O-C-A-D":** **O**rdered · **C**hangeable · **A**ny type · **D**uplicates allowed

---

## 1. Creating Lists

```python
a = []                    # empty
b = [1, 2, 3]             # literal
c = list("abc")           # ['a', 'b', 'c']
d = list(range(5))        # [0, 1, 2, 3, 4]
e = [0] * 3               # [0, 0, 0]
f = [1, "hi", 3.5, True]  # mixed types are OK
```

🧠 **Tip:** `[]` makes a list; `list(x)` turns *x* into a list.

---

## 2. Indexing: Get One Item

```python
nums = [10, 20, 30, 40, 50]
#        0   1   2   3   4    ← positive index
#       -5  -4  -3  -2  -1    ← negative index

nums[0]    # 10  (first)
nums[-1]   # 50  (last)
```

🧠 **Tip:** Indexes **start at 0**; `-1` means **last**.
⚠️ `nums[10]` → `IndexError`

---

## 3. Slicing: Get Many Items

**Syntax:** `list[start : stop : step]`. The **stop index is NOT included.**

```python
nums[1:4]    # [20, 30, 40]
nums[:3]     # [10, 20, 30]      first 3
nums[2:]     # [30, 40, 50]      from index 2 to end
nums[::2]    # [10, 30, 50]      every 2nd
nums[::-1]   # [50, 40, 30, 20, 10]  REVERSED
nums[:]      # shallow copy
```

🧠 **Tip:** "Start **in**, stop **out**." Slicing never raises `IndexError`.

---

## 4. Changing Items (Lists Are Mutable)

```python
nums[0] = 99          # replace one
nums[1:3] = [7, 8]    # replace a slice
```

---

## 5. Adding Items: "A-I-E"

| Method | What it does | Example |
|---|---|---|
| `append(x)` | Adds **one** item at the end | `[1,2].append(3)` → `[1,2,3]` |
| `insert(i, x)` | Adds an item **at index i** | `[1,3].insert(1,2)` → `[1,2,3]` |
| `extend(iter)` | Adds **many** items at the end | `[1].extend([2,3])` → `[1,2,3]` |

⚠️ `append([4,5])` → `[1,2,3,[4,5]]` (nested!), while `extend([4,5])` → `[1,2,3,4,5]`

---

## 6. Removing Items: "R-P-D-C"

| Method | Removes by | Returns? |
|---|---|---|
| `remove(x)` | **Value** (first match) | ❌ None |
| `pop()` / `pop(i)` | **Index** (default last) | ✅ the item |
| `del lst[i]` | **Index / slice** | ❌ (statement) |
| `clear()` | **Everything** | ❌ None |

```python
x = [1, 2, 3, 2]
x.remove(2)    # [1, 3, 2]
x.pop()        # returns 2 → [1, 3]
del x[0]       # [3]
x.clear()      # []
```

⚠️ `remove()` of a missing value → `ValueError`

---

## 7. Searching & Counting

```python
x = [5, 3, 5, 1]
x.index(5)     # 0 (first position)
x.count(5)     # 2
5 in x         # True
9 not in x     # True
len(x)         # 4
```

---

## 8. Sorting & Reversing

| Action | In place (changes list, returns `None`) | New list (original unchanged) |
|---|---|---|
| Sort | `x.sort()` | `sorted(x)` |
| Reverse | `x.reverse()` | `x[::-1]` or `list(reversed(x))` |

```python
x.sort(reverse=True)          # descending
words.sort(key=len)           # by length
words.sort(key=str.lower)     # case-insensitive
```

⚠️ **Classic bug:** `x = x.sort()` → `x` becomes `None`!
🧠 **Tip:** **Method** = changes the original. **Function** = gives you a new one.

---

## 9. Operators

```python
[1, 2] + [3]      # [1, 2, 3]   concatenate
[0] * 3           # [0, 0, 0]   repeat
[1, 2] == [1, 2]  # True        compare
min(x), max(x), sum(x)
```

---

## 10. Looping

```python
for item in fruits:                 # items
    print(item)

for i, item in enumerate(fruits):   # index + item
    print(i, item)

for a, b in zip(list1, list2):      # two lists together
    print(a, b)
```

⚠️ Don't add or remove items **while looping** over the same list. Loop over a copy: `for x in lst[:]`

---

## 11. List Comprehension ⭐ (Very Important)

**Pattern:** `[EXPRESSION for ITEM in ITERABLE if CONDITION]`

```python
squares = [n * n for n in range(5)]           # [0, 1, 4, 9, 16]
evens   = [n for n in range(10) if n % 2 == 0] # [0, 2, 4, 6, 8]
labels  = ["even" if n % 2 == 0 else "odd" for n in range(3)]
flat    = [v for row in matrix for v in row]   # flatten 2D
```

🧠 **Tip:** Read it as "**give me** *expression* **for each** *item* **where** *condition*".
⚠️ `if` at the end = **filter**. `if/else` at the front = **choose a value**.

---

## 12. Unpacking

```python
a, b, c = [1, 2, 3]
first, *rest = [1, 2, 3, 4]    # first=1, rest=[2,3,4]
*start, last = [1, 2, 3, 4]    # last=4
a, b = b, a                    # swap
print(*nums)                   # spread into arguments
```

---

## 13. Nested Lists (2D)

```python
grid = [[1, 2, 3],
        [4, 5, 6]]
grid[1][2]    # 6  → [row][col]
```

⚠️ **Trap:** `[[0]*3]*3` makes **3 references to the SAME row**!
✅ **Correct:** `[[0]*3 for _ in range(3)]`

---

## 14. Copying: Reference vs Copy ⚠️

```python
a = [1, 2, 3]
b = a            # SAME list (just another name)
b.append(4)      # a is ALSO [1, 2, 3, 4]!

c = a.copy()     # shallow copy (also a[:] or list(a))

import copy
d = copy.deepcopy(nested)   # copies inner lists too
```

| Type | Copies outer list | Copies inner lists |
|---|---|---|
| `b = a` | ❌ | ❌ |
| `a.copy()` / `a[:]` | ✅ | ❌ |
| `copy.deepcopy(a)` | ✅ | ✅ |

---

## 15. Useful Built-ins With Lists

```python
len(x)  sum(x)  min(x)  max(x)
sorted(x)  reversed(x)  enumerate(x)  zip(a, b)
any(x)     # True if ANY item is truthy
all(x)     # True if ALL items are truthy
list(map(str, x))              # apply a function to each
list(filter(lambda n: n > 0, x))
",".join(["a", "b"])           # list → string "a,b"
"a b c".split()                # string → list
```

---

## 16. Speed (Big-O) Cheat Table

| Operation | Speed |
|---|---|
| `x[i]`, `x[i] = v` | ⚡ O(1) |
| `append`, `pop()` (end) | ⚡ O(1) |
| `insert(0, v)`, `pop(0)` | 🐢 O(n) |
| `v in x`, `remove`, `index` | 🐢 O(n) |
| `sort()` | O(n log n) |

🧠 **Tip:** The **end** of a list is fast, the **front** is slow. Need a fast front? Use `collections.deque`.
Need many `in` checks? Use a `set`.

---

## 17. List vs Other Structures

| | List | Tuple | Set | Dict |
|---|---|---|---|---|
| Syntax | `[1,2]` | `(1,2)` | `{1,2}` | `{"a":1}` |
| Ordered | ✅ | ✅ | ❌ | ✅ |
| Changeable | ✅ | ❌ | ✅ | ✅ |
| Duplicates | ✅ | ✅ | ❌ | Keys ❌ |
| Index access | ✅ | ✅ | ❌ | By key |

---

## 18. Top 6 Mistakes to Remember

1. `x = x.sort()` → `None` (use `sorted(x)` or just `x.sort()`)
2. `b = a` is **not** a copy
3. `[[0]*3]*3` gives shared rows
4. `append(list)` nests the list; use `extend`
5. Changing a list while looping over it
6. Mutable default argument: `def f(x=[])` ❌ → use `def f(x=None)` ✅

---

## 🎯 Quick Revision (Read This Last)

```
CREATE   → [], list(), [0]*n, comprehension
ACCESS   → x[i], x[-1], x[a:b:s], x[::-1]
ADD      → append(1) · insert(i,x) · extend(many)
REMOVE   → remove(value) · pop(index) · del · clear
FIND     → in · index() · count() · len()
ORDER    → sort()/sorted() · reverse()/[::-1]
COPY     → copy() / [:] shallow · deepcopy() deep
LOOP     → for · enumerate · zip
POWER    → [expr for x in it if cond]
```
