# Phase 1: Python Fundamentals Refresh

*Coming from C++? This will feel familiar in structure but simpler in syntax.*

## 📋 What You'll Learn

- Variables and data types (no type declarations!)
- Operators and expressions
- Control flow (if/elif/else, for, while)
- Functions (parameters, returns, default values)
- Lists, dictionaries, and tuples
- String operations
- File I/O
- Error handling (try/except/finally)
- OOP basics (classes, methods, inheritance)

## 📚 Exercises (in order)

### ✅ 01_hello_world.py
**Topics**: Variables, data types, print, input

- [x] Hello World
- [x] Variables and assignment
- [x] Data types (int, float, str, bool)
- [x] Type conversion
- [x] Basic arithmetic
- [x] String concatenation

### ✅ 02_control_flow.py
**Topics**: if/elif/else, for, while, list comprehensions

- [x] if/elif/else statements
- [x] Logical operators (and, or, not)
- [x] for loops
- [x] while loops
- [x] break and continue
- [x] List comprehensions

### ⏳ Coming Next

**03_functions.py** - Functions, parameters, scope
**04_data_structures.py** - Lists, dicts, tuples (important!)
**05_oop_basics.py** - Classes and objects
**06_file_io_errors.py** - File handling and exceptions

## 🎯 Key Differences from C++

| Feature | C++ | Python |
|---------|-----|--------|
| **Types** | Declared | Inferred |
| **Variables** | `int x = 5;` | `x = 5` |
| **Syntax** | Semicolons required | Indentation-based |
| **Memory** | Manual/RAII | Automatic (garbage collection) |
| **Arrays** | Fixed-size | Lists (dynamic) |
| **Loops** | C-style or range | Pythonic (for x in list) |
| **Strings** | std::string | Built-in, very flexible |

## 💡 Learning Strategy

1. **Read the comments** in each file first
2. **Run the code** - don't just read it
3. **Modify examples** - change values, test edge cases
4. **Do exercises** - they're not optional!
5. **Google errors** - understand the error message
6. **Commit when done** - `git add . && git commit -m "Complete 01_hello_world"`

## ⚡ Quick Python Tips

```python
# No type declarations needed
x = 10  # int
y = 3.14  # float
name = "Python"  # string

# Indentation matters!
if x > 5:
    print("Greater than 5")
else:
    print("Less than or equal to 5")

# Lists are super flexible
numbers = [1, 2, 3, 4, 5]
numbers.append(6)  # Add element

# List comprehensions are powerful
squares = [x**2 for x in numbers]  # [1, 4, 9, 16, 25, 36]
```

## 🚀 When You're Done

Once you complete all 6 files:
1. Review the concepts
2. Move to Phase 2: Data Scripts
3. Build something with what you've learned!

---

**Status**: 🟢 Ready to start

**Estimated Time**: 2-3 weeks (1-2 hours daily)
