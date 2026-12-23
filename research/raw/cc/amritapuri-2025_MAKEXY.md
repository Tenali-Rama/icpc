L - X To Y Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### L - X To Y

*As part of the National Supercomputing Mission, researchers are testing a high-precision arithmetic unit for an indigenous supercomputer. This unit operates on an extremely large bit-width of 1010010^{100}10100 bits to handle complex scientific simulations. To verify the efficiency of the data bus, engineers must transform an initial bit-string x into a target configuration y using the processor's two core hardware instructions: an incremental step (adding 1) and a global bit-shuffle (reordering the bit-stream). Because these operations consume clock cycles, the goal is to determine the most efficient path between these two massive numerical states to optimize the supercomputer's throughput.*

---

You are given two integers xxx and yyy, in a 1010010^{100}10100 bits system. For example, x=5x = 5x=5 is represented as 00…00⏟(10100−3) zeros 101\underbrace{00\ldots 00}\_{(10^{100}-3) \text{ zeros}}\ 101(10100−3) zeros00…00​​ 101.

In each turn, you can perform one of the following two operations on xxx:

* Add 111 to xxx. If xxx overflows, it becomes 000.
* Reshuffle the bits of xxx. That is, rearrange the bits of xxx in any order you want. For example, if xxx has binary representation 00…00⏟(10100−3) zeros 101\underbrace{00\ldots 00}\_{(10^{100}-3) \text{ zeros}}\ 101(10100−3) zeros00…00​​ 101, you can rearrange it to 00…00⏟(10100−3) zeros 110\underbrace{00\ldots 00}\_{(10^{100}-3) \text{ zeros}}\ 110(10100−3) zeros00…00​​ 110 or 1 00…00⏟(10100−2) zeros 11\ \underbrace{00\ldots 00}\_{(10^{100}-2) \text{ zeros}}\ 11 (10100−2) zeros00…00​​ 1, etc.

Find the minimum number of turns needed to make xxx equal to yyy.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of a single line of input, containing two space-separated integers xxx and yyy.

### Output Format

For each test case, output a single integer — the minimum number of turns needed to change xxx to yyy.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤x,y≤10181 \le x, y \le 10^{18}1≤x,y≤1018

### Sample 1:

Input

Output

```
4
1 2
3 1
3 4
7 7
```

```
1
2
1
0
```

### Explanation:

**Test case 111:** A single addition is enough to turn x=1x = 1x=1 into y=2y = 2y=2.

**Test case 222:** An optimal solution is as follows:

1. Add 111 to xxx. It now equals 444.
2. Shuffle the bits of xxx.  
   Since x=00…00100x = 00\ldots 00100x=00…00100 currently, it can be shuffled to become 00…0000100\ldots 00 00100…00001, which is equal to yyy.

So, the answer is 222. It can be shown that one move is not enough.

**Test case 444:** xxx is already equal to yyy.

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
1 2
3 1
3 4
7 7

Visualize Code

RunSubmit