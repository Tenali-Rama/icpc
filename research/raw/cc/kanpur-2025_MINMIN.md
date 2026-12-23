F - Minimize Minimum Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### F - Minimize Minimum

You are given an array aaa of length nnn, where nnn is even.  
You need to partition aaa into two disjoint subsequences†^\dagger† s1s\_1s1​ and s2s\_2s2​ of length n2\dfrac{n}{2}2n​ each such that the minimum value of ∣s1[i]−s2[i]∣\left|s\_1[i] - s\_2[i]\right|∣s1​[i]−s2​[i]∣ over 1≤i≤n21 \le i \le \dfrac{n}{2}1≤i≤2n​ is as small as possible.

More formally, you need to choose two disjoint subsequences s1s\_1s1​ and s2s\_2s2​ from aaa, each containing exactly n2\dfrac{n}{2}2n​ elements.  
Among all such partitions, find the one that minimizes min⁡1≤i≤n2∣s1[i]−s2[i]∣\min\_{1 \le i \le \frac{n}{2}} \left|s\_1[i] - s\_2[i]\right|min1≤i≤2n​​∣s1​[i]−s2​[i]∣, and output this minimum value.

Here, ∣x∣|x|∣x∣ refers to the absolute value of xxx.  
For example, ∣2∣=2,∣−3∣=3,∣0∣=0|2| = 2, |-3| = 3, |0| = 0∣2∣=2,∣−3∣=3,∣0∣=0.

---

†^\dagger† An array bbb is said to be a subsequence of another array aaa if bbb can be obtained from aaa by deleting some of its elements, without changing the order of the remaining elements.  
For example, if a=[2,1,3,2]a = [2, 1, 3, 2]a=[2,1,3,2], some examples of its subsequences are [2],[1,3],[2,3,2],[2,2][2], [1, 3], [2, 3, 2], [2, 2][2],[1,3],[2,3,2],[2,2]. However, [4,2][4, 2][4,2] and [1,2,2][1, 2, 2][1,2,2] are *not* subsequences of this array.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of two lines of input.
  + The first line of each test case contains a single integer nnn — the length of the array aaa.
  + The second line contains nnn space-separated integers a1,a2,…,ana\_1, a\_2, \ldots, a\_na1​,a2​,…,an​.

### Output Format

For each test case, output a single integer — the minimum possible value of min⁡1≤i≤n2∣s1[i]−s2[i]∣\min\_{1 \le i \le \frac{n}{2}} \left|s\_1[i] - s\_2[i]\right|min1≤i≤2n​​∣s1​[i]−s2​[i]∣ over all valid partitions of aaa into (s1,s2)(s\_1, s\_2)(s1​,s2​).

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 2≤n≤2⋅1052 \leq n \leq 2\cdot 10^52≤n≤2⋅105
* nnn is even.
* 1≤ai≤1091 \le a\_i \le 10^91≤ai​≤109
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
3
2
1 5
4
40 40 2 30
6
5 10 2 3 30 40
```

```
4
0
1
```

### Explanation:

**Test case 111:** Choose s1=[1]s\_1 = [1]s1​=[1] and s2=[5]s\_2 = [5]s2​=[5]. This gives us a difference of ∣1−5∣=4|1 - 5| = 4∣1−5∣=4. No other difference is possible since this is the only possible split into subsequences.

**Test case 222:** Choose s1=[40,30]s\_1 = [40, 30]s1​=[40,30] (indices 111 and 444), and s2=[40,2]s\_2 = [40, 2]s2​=[40,2] (indices 222 and 333).  
This gives us ∣s1[1]−s2[1]∣=∣40−40∣=0|s\_1[1] - s\_2[1]| = |40 - 40| = 0∣s1​[1]−s2​[1]∣=∣40−40∣=0, which is clearly optimal.

**Test case 333:** Choose s1=[5,2,30]s\_1 = [5, 2, 30]s1​=[5,2,30] (indices 111, 333, and 555), and s2=[10,3,40]s\_2 = [10, 3, 40]s2​=[10,3,40] (indices 222, 444, and 666).  
This gives us ∣s1[2]−s2[2]∣=∣2−3∣=1|s\_1[2] - s\_2[2]| = |2 - 3| = 1∣s1​[2]−s2​[2]∣=∣2−3∣=1, which is clearly optimal.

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

3
2
1 5
4
40 40 2 30
6
5 10 2 3 30 40

Visualize Code

RunSubmit