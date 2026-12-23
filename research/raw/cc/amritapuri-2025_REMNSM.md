B - Fair Removals Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### B - Fair Removals

*As part of the National Quantum Mission, researchers in Bengaluru are developing India’s first indigenous superconducting quantum processor. During the initialization phase, qubits are represented as binary strings that must be purified to reach a ground state. The hardware allows for a specific decoherence operation where any three-qubit subsequence containing both '0' and '1' states can be collapsed and removed from the chain. To achieve maximum quantum coherence, the researchers need to reduce these strings to their shortest possible length. By calculating the minimum final length, you are helping to optimize the error-correction protocols for the next generation of Indian supercomputers.*

---

You are given a **binary** string sss of length nnn.

In one operation, you can choose a subsequence†^\dagger† of sss of length 333 such that it contains at least one occurrence of **both** the characters 0\texttt{0}0 and 1\texttt{1}1, and delete it from the string. You cannot perform the operation if the length of the string is smaller than 333.
The remaining characters are concatenated without changing their relative order.

Find the **minimum** possible final length of the string sss after performing this operation any number of times.

†^\dagger† A subsequence is a sequence that can be derived from the given sequence by deleting zero or more elements without changing the order of the remaining elements.  
For example, 100\tt{100}100 and 11\tt{11}11 are subsequences of 1001\tt{1001}1001, but 010\tt{010}010 and 111\tt{111}111 are not.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of two lines of input.
  + The first line of each test case contains a single integer nnn — the length of the binary string.
  + The second line contains the binary string sss.

### Output Format

For each test case, output a single integer — the minimum possible final length of the string.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤n≤2⋅1051 \leq n \leq 2\cdot 10^51≤n≤2⋅105
* si∈{0, 1}s\_i \in \{\texttt{0, 1}\}si​∈{0, 1}
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
4
2
01
3
010
3
000
6
001000
```

```
2
0
3
3
```

### Explanation:

**Test case 111:** The string's length is less than three, so no operation can be performed. The answer is thus the length of the string, i.e. 222.

**Test case 222:** We can choose the entire string in one operation, since it has length 333 and contains both 000's and 111's.  
This deletes the entire string, so the answer is 000.

**Test case 333:** All the characters of sss are equal, so no operation can be performed.

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[nishank\_adm](https://www.codechef.com/users/nishank_adm)

C++

​

1

2

3

4

5

6

7

8

#include <bits/stdc++.h>

using namespace std;

int main() {

// your code goes here

}

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

4
2
01
3
010
3
000
6
001000

Visualize Code

RunSubmit