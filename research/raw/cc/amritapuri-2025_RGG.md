F - Red Green Game Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### F - Red Green Game

*As India establishes its first major semiconductor fabrication plant, engineers are fine-tuning the automated logic gates used in 28nm chip production. Two control algorithms, Alice and Bob, take turns processing a stream of logic signals represented by Red (Low-energy) and Green (High-energy) pulses. Both algorithms begin with an internal state of "Low" (Red). Processing a Green pulse flips the algorithm's state between Low and High, while a Red pulse keeps the current state locked. The efficiency of the final circuit depends on how many algorithms end in the "High" state. Alice's logic is designed to maximize this high-energy output, while Bob’s error-correction logic seeks to minimize it to prevent overheating.*

---

Alice and Bob play a game. They initially have xxx red balls and yyy green balls.

Alice and Bob each have a color that is initially *red*. They take turns alternately, with Alice going first. On each turn, a player does the following:

* Pick a ball and remove it.
* If the picked ball is *red*, the player's color remains unchanged.
* If the picked ball is *green*, the player's color flips: if it was *red*, it becomes *green*, and if it was *green*, it becomes *red*.

The game ends when there are no balls left.

The score of the game is the total number of *green* colors at the end (i.e., count how many players have *green* at the end).  
Alice wants to maximize the score, while Bob wants to minimize it.

Determine the score if both players play optimally.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of a single line of input, containing two space-separated integers xxx and yyy — the number of red and green balls, respectively.

### Output Format

For each test case, output a single integer — the score of the game if both players play optimally.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 0≤x,y≤1090 \leq x, y \leq 10^90≤x,y≤109
* x+y≥1x+y \ge 1x+y≥1

### Sample 1:

Input

Output

```
4
1 0
0 1
2 1
0 2
```

```
0
1
1
2
```

### Explanation:

**Test case 111:** Alice's only move is to choose a red ball, which doesn't change her color.  
The game then ends with both players having red. The answer is 000.

**Test case 222:** Alice's only move is to choose a green ball, which changes her color from red to green.  
The game then ends with Alice having green and Bob having red. The answer is 111, since one player has green.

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
1 0
0 1
2 1
0 2

Visualize Code

RunSubmit