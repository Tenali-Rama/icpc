G - Score Queries Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### G - Score Queries

*As part of the National Green Hydrogen Mission, a distribution hub manages n hydrogen storage tanks, where ai​ represents the current pressure level of the i-th tank. To safely transport the hydrogen to industrial units, engineers use specialized extraction valves. In a single extraction cycle, a technician can select a group of tanks to depressurize by 1 unit each, provided that every selected tank currently has a distinct pressure level to prevent resonance in the manifold system. The efficiency of a configuration is measured by its score: the minimum number of extraction cycles required to completely empty all tanks. As the hub receives real-time supply updates, the pressure in tank p is frequently adjusted to a new value x. Your task is to calculate the efficiency score of the entire array after each update to ensure the facility maintains optimal throughput for India’s burgeoning green energy grid.*

---

Suppose you are given an array bbb consisting of mmm positive integers.

You can modify bbb by performing the following operation:

* Select a subsequence sss of indices from {1,2,…,m}\{1, 2, \ldots, m\}{1,2,…,m} such that bi≠bjb\_i \ne b\_jbi​=bj​ for all pairs (i,j)(i, j)(i,j) where i<ji < ji<j and both iii and jjj are in sss (i.e., all selected indices must have distinct values in bbb).
* Subtract 111 from bib\_ibi​ for all iii in sss.

Define score(b)\text{score}(b)score(b) to be the minimum number of operations needed to make all mmm elements of bbb equal to 000.

---

You are given an array aaa consisting of nnn positive integers.

There will be qqq updates. In each update, you will be given two integers ppp and xxx, and you need to update ap:=xa\_p := xap​:=x.  
After each update, print score(a)\text{score}(a)score(a).

Updates to the array are permanent.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains two space-separated integers nnn and qqq — the length of the array and the number of updates to it.
  + The second line contains nnn space-separated integers a1,…,ana\_1, \ldots, a\_na1​,…,an​
  + The next qqq lines describe the updates. The iii-th of these qqq lines contains two space-separated integers pip\_ipi​ and xix\_ixi​, denoting a point update of the form api:=xia\_{p\_i} := x\_iapi​​:=xi​.

### Output Format

For each test case, output qqq lines. The iii-th line should contain a single integer — the score of the array aaa after the iii-th update.

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 1≤n,q≤2⋅1051 \leq n, q \leq 2\cdot 10^51≤n,q≤2⋅105
* 1≤ai≤1091 \le a\_i \le 10^91≤ai​≤109
* 1≤pi≤n1 \le p\_i \le n1≤pi​≤n
* 1≤xi≤1091 \le x\_i \le 10^91≤xi​≤109
* The sum of nnn and the sum of qqq over all test cases each won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
1
3 3
1 1 1
3 1
2 2
1 343
```

```
3
3
343
```

### Explanation:

**Test case 111:** The array is initially [1,1,1][1, 1, 1][1,1,1].

1. The first update functionally doesn't change the array, so it remains [1,1,1][1, 1, 1][1,1,1].
   * We can't pick duplicate elements, so we're forced to perform one operation on each index. The score of the array is 333.
2. The second update sets a2=2a\_2 = 2a2​=2, so now the array is [1,2,1][1, 2, 1][1,2,1]. The score of the array remains 333, since we can do the following:
   * Move 111: pick the subsequence [2,1][2, 1][2,1] and subtract 111 from each element.  
     Now, a=[1,1,0]a = [1, 1, 0]a=[1,1,0].
   * Moves 222 and 333: pick [1][1][1].
3. The third update sets a1=343a\_1 = 343a1​=343, so that the array is now [343,2,1][343, 2, 1][343,2,1]. It can be shown that the score of this array is 343343343.

---

More Info

Time limit4 secs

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

1
3 3
1 1 1
3 1
2 2
1 343

Visualize Code

RunSubmit