# Step 2: Control Flow

## 🎯 What You'll Learn
- Making decisions with if/else statements
- Repeating code with loops
- Boolean logic (True, False, and, or, not)
- Breaking out of loops

## 📚 Key Concepts

### if/else Statements
Use these to make decisions in your code. The code inside the `if` block only runs if the condition is True.

```python
age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")
```

### Comparison Operators
- `==` (equal to)
- `!=` (not equal to)
- `>` (greater than)
- `<` (less than)
- `>=` (greater than or equal)
- `<=` (less than or equal)

### elif (else if)
Used for multiple conditions:

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
```

### for Loops
Repeat code a specific number of times or for each item in a collection:

```python
for i in range(3):
    print(i)  # Prints 0, 1, 2

for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

### while Loops
Repeat code while a condition is True:

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

### Boolean Logic
- `and` - Both conditions must be True
- `or` - At least one condition must be True
- `not` - Negates the condition

```python
if age > 13 and age < 20:
    print("Teenager")
```

## 🔑 Key Takeaways
1. ✅ Use `if`, `elif`, `else` for decision-making
2. ✅ Use `for` loops to iterate a known number of times
3. ✅ Use `while` loops when you don't know how many iterations
4. ✅ Indentation matters! It shows what's inside a block
5. ✅ Use `break` to exit a loop early

## 💾 Common Mistakes to Avoid
- ❌ Using `=` (assignment) instead of `==` (comparison) in conditions
- ❌ Forgetting the colon `:` after if/else/for/while
- ❌ Incorrect indentation
- ❌ Infinite loops (while loop with condition that's always True)

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises