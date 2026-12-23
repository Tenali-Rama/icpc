H - Prefix Game Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### H - Prefix Game

Alice and Bob are playing a game.  
There are nnn piles of stones, denoted by the array aaa, with the piles satisfying the condition that a1≥a2≥⋯≥ana\_1 \ge a\_2 \ge \dots \ge a\_na1​≥a2​≥⋯≥an​ (that is, the piles are arranged in non-increasing order).

On their turn, a player can choose an index iii (1≤i≤n1 \le i \le n1≤i≤n) and a **positive** integer xxx, and take xxx stones from each of the piles a1,a2,…,aia\_1, a\_2, \dots, a\_ia1​,a2​,…,ai​.  
However, after each turn, the condition a1≥a2≥⋯≥ana\_1 \ge a\_2 \ge \dots \ge a\_na1​≥a2​≥⋯≥an​ must still be satisfied.

The players take turns, with Alice going first. The player who cannot make a valid move loses. Both players play optimally.

Determine who wins the game.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of two lines of input.
  + The first line of each test case contains a single integer nnn — the number of piles of stones.
  + The second line contains nnn space-separated integers a1,a2,…,ana\_1, a\_2, \ldots, a\_na1​,a2​,…,an​.

### Output Format

For each test case, output Alice\texttt{Alice}Alice if Alice wins, and Bob\texttt{Bob}Bob otherwise.

You can output the answer in any case (upper or lower). For example, the strings bOb\texttt{bOb}bOb, bob\texttt{bob}bob, Bob\texttt{Bob}Bob, and BOB\texttt{BOB}BOB will all be recognized as valid responses for cases where Bob is the winner.

### Constraints

* 1≤t≤1041 \le t \le 10^41≤t≤104
* 1≤n≤2⋅1051 \le n \le 2 \cdot 10^51≤n≤2⋅105
* 1≤ai≤1091 \le a\_i \le 10^91≤ai​≤109
* a1≥a2≥…≥ana\_1 \ge a\_2 \ge \ldots \ge a\_na1​≥a2​≥…≥an​
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
2
2
2 1
3
1 1 1
```

```
Bob
Alice
```

### Explanation:

**Test case 111:** Alice has two possible first moves:

* Choose i=1i = 1i=1 and x=1x = 1x=1, which will turn the piles into [1,1][1, 1][1,1].  
  Bob can win this by choosing i=2i = 2i=2 and x=1x = 1x=1 on his turn, after which Alice has no move.
* Choose i=2i = 2i=2 and x=1x = 1x=1, which will turn the piles into [1,0][1, 0][1,0].  
  Bob can win this by choosing i=1i = 1i=1 and x=1x = 1x=1 on his turn, after which Alice has no move again.

So, Bob is able to win no matter what Alice does.  
Note that for example Alice cannot choose i=1i = 1i=1 and x=2x = 2x=2 on her turn, since that would turn the piles into [0,1][0, 1][0,1] and break the non-increasing criterion.

**Test case 222:** Alice can choose i=3i = 3i=3 and x=1x = 1x=1, turning the piles into [0,0,0][0, 0, 0][0,0,0] and hence winning.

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

2
2
2 1
3
1 1 1

Visualize Code

RunSubmit