'''
README:
sortString, gen_permutations functions.

DESCRIPTION(sortString):
The sortString function sorts the characters in a given string in ascending order and returns the sorted string.
DESCRIPTION(gen_permutations):
The gen_permutations function generates all unique permutations of a given string. It uses recursion and memoization to optimize the generation process. The function uses recursion to break down the permutation generation problem into smaller subproblems.

PARAMETERS(sortString):
- s: A string value whose characters are to be sorted.
PARAMETERS(gen_permutations):
- s: A string value for which all unique permutations are to be generated.

LIMITATIONS(sortString):
1. The function assumes that the input is a valid string. If the input contains non-string data types, it may result in an error.
2. The function sorts characters based on their ASCII values, which may not be suitable for all locales or character sets.
LIMITATIONS(gen_permutations):
1. The function's efficiency decreases significantly with the increase in the length of the string due to the factorial growth in the number of permutations.
2. The function may consume a large amount of memory for storing intermediate permutations, especially for longer strings.

STRUCTURES(sortString):
- n/a
STRUCTURES(gen_permutations):
- A for-loop iterates over each character in the string. For each character, it creates a new string by removing the character and recursively generating permutations of the remaining string.
- If-statements check the memory dictionary to retrieve previously computed permutations and avoid redundant computations.
- Another for-loop combines the current character with each permutation of the remaining characters and appends the result to the list of permutations.
- The result of each unique permutation is stored in the memory dictionary to prevent duplicates and optimize performance.

OUTPUT(sortString):
The function returns a new string with characters sorted in ascending order.
OUTPUT(gen_permutations):
The function returns a list of all unique permutations of the input string.
'''

def sortString(s):
    return ''.join(sorted(s))

memory = {}
def gen_permutations(s):
    if len(s) == 1:
        result = [s]  # Base case: single character, return itself
        memory[s] = [s]
    else:
        result = []
        for i, char in enumerate(s):
            rest = s[:i] + s[i+1:]  # Remove the current character
            dkey = sortString(rest)
            if dkey in memory:
                rest_permutations = memory[dkey]
            else:
                rest_permutations = gen_permutations(rest)
            # Combine the current character with each permutation from the rest
            for j in range(len(rest_permutations)):
                appendBatch = char + rest_permutations[j]
                dkey = sortString(appendBatch)

                if memory.get(dkey) == None or appendBatch not in memory[dkey]:
                    result.append(appendBatch)
                    memory[dkey] = result

    return result

if __name__ == '__main__':
    # Example usage:
    memory = {}
    print(gen_permutations("AAB"))
    print('\n')
    print(memory)

    memory = {}
    print('\n')
    print(gen_permutations("AABC"))
    print('\n')
    print(memory)
