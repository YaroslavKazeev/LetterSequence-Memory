# Letter Sequence Generator with Memory Optimization

A Python script that implements efficient string permutation generation with memory optimization and string sorting functionality.

## Features

### 🔤 String Sorting (`sortString`)

- Sorts characters in a string in ascending order
- Uses Python's built-in `sorted()` function
- Returns a new string with characters arranged alphabetically

### 🧠 Permutation Generator (`gen_permutations`)

- Generates all unique permutations of a given string
- Implements recursive algorithm with memoization
- Optimized to avoid duplicate computations
- Memory-efficient for handling repeated characters

## How It Works

### Algorithm Overview

1. **Base Case**: Single character strings return themselves
2. **Recursive Case**: For each character in the string:
   - Remove the current character
   - Generate permutations of the remaining string
   - Combine the current character with each permutation
3. **Memory Optimization**: Uses a dictionary to cache previously computed permutations
4. **Duplicate Prevention**: Checks for existing permutations before adding new ones

### Memory Management

- Uses a global `memory` dictionary to store computed permutations
- Keys are sorted strings to handle anagrams efficiently
- Prevents redundant computations for repeated substrings

## Usage

### Basic Examples

```python
# Sort a string
sorted_string = sortString("hello")  # Returns "ehllo"

# Generate permutations
permutations = gen_permutations("AAB")
# Returns: ['AAB', 'ABA', 'BAA']

# More complex example
permutations = gen_permutations("AABC")
# Returns: ['AABC', 'AACB', 'ABAC', 'ABCA', 'ACAB', 'ACBA',
#           'BAAC', 'BACA', 'BCAA', 'CAAB', 'CABA', 'CBAA']
```

### Running the Script

```bash
python LetterSequence+Memory.py
```

This will execute the example usage in the `__main__` section.

## Technical Details

### Function Specifications

#### `sortString(s)`

- **Input**: String `s`
- **Output**: Sorted string
- **Time Complexity**: O(n log n) where n is string length
- **Space Complexity**: O(n)

#### `gen_permutations(s)`

- **Input**: String `s`
- **Output**: List of unique permutations
- **Time Complexity**: O(n!) where n is string length
- **Space Complexity**: O(n! \* n) for storing all permutations

### Limitations

#### `sortString`

1. Assumes valid string input
2. Sorts based on ASCII values (may not be locale-aware)

#### `gen_permutations`

1. Performance degrades exponentially with string length
2. Memory usage grows factorially with input size
3. Not suitable for very long strings (>10 characters)

### Memory Structure

- **Global Dictionary**: `memory = {}`
- **Keys**: Sorted string representations
- **Values**: Lists of permutations for that sorted string

## Use Cases

- **Anagram Generation**: Find all possible arrangements of letters
- **String Analysis**: Study character patterns and frequencies
- **Educational Tool**: Demonstrate recursive algorithms and memoization
- **Algorithm Practice**: Learn about permutation generation techniques
