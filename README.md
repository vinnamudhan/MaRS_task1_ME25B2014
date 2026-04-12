# MaRS Task 1

## Details
- Name: VINNAMUDHAN S R
- Roll No: ME25B2014
- Subsystem : Software


## Light dose

### Learning Experience
Linux basic commands were already taught to me in the introduction of Problem Solving and Programming course in my first semester. This task provided me an opportunity to revise them and learn some more new commands like displaying CPU usage, date and time, and shutting down the system. I also learnt about bash scripting, which I did not know before.

### Resources Used
- Cheat sheet which was given in the task pdf
- Google and ChatGPT for unknown commands

### Challenges faced
I didn't face any major challenges in light dose.



## Medium dose


### Question 1

#### Learning Experience
This problem served as a revision to the coordinate transformations, which I learned during my JEE preparation.

#### Challenges faced
The question states that the camera is fixed on top of the rover, and is fixed in position and angle w.r.t the rover. But, the values of the position of the camera relative to the rover is not given anywhere. In the input, the only values given are the location and rotation of the rover, and the position of the object relative to the camera. So, I assumed that the camera is fixed in centre of the rover (Since the problem does not provide any explicit offset or transformation between rover and camera) and the rover position=camera position and rover rotation=camera rotation. I wrote the code accordingly.

#### Resources Used
Textbooks and Google for formulae
LLM's for doubts in approach

#### My Approach
To solve the problem, we apply coordinate transformations using rotation matrices and translation vectors to convert object coordinates from camera frame to world frame.


### Question 2

#### Learning Experience
I knew a little about morse code and its usage in communication. I learnt the specific codes and patterns used in morse code.

#### Resources Used
- Morse code from google

#### My Approach
Morse code consists of spaces, "." and "-" . Every letter in the alphabet has its own corresponding code consisting of "." and "-". After each letter, a gap(single space)is given to signify the end of that letter. After every word, 3 gaps(3 spaces) are given to signify the end of that word. I programmed this in python by first splitting the given morse code along 3 spaces, so that i had each word of morse code in a list. Then, I iterated the list, and split the word along each space to get the code corresponding to a single letter. I compared this letter in morse code which i got, with a premade dictionary which had each alphabet mapped with the corresponding morse code. I then concatenated the corresponding letter to the result string and then printed the result at the end.

#### Challenges faced
No major challenges faced


### Question 3

#### Learning Experience
This question was just pattern recognition.

#### Resources Used
- Google for some syntax

#### My Approach
From the given example, we can easily identify that each letter is shifted by n alphabets, where n is the position of the letter from left. I first converted the given input to uppercase, since the problem requires it. Then, I iterate a loop for i times, where i is the length of the text. I got the ASCII value of the given letter by using "ord()", and then I converted each letter to numbers from 0-25 (a-0, z-25) for easier handling. I then shifted the letter to the left by i positions, where i is the position of the letter in the text from left. I used modulo because without it, if 'A-0' has to be shifted by 2 positions, 0-2 would be -2, which doesnt correspond to any letter. By using modulo, we get -2 % 26= 24 = 'Y'. Using modulo ensures proper wrapping of alphabets, on both sides.

#### Challenges faced
I first wrote the code without modulo, and received correct output for the given example. But i tried other examples just in case, and found that i received wrong output. When I backtraced, I found out that I was not handling the wrapping of letters. I rewrote the code using modulo and got the right answer.


### Question 4

#### Learning Experience
This question was a little confusing and unclear, so I assumed many things and wrote the program as whatever I understood. 

#### Resources Used
- Google for variance formula

#### My Approach
In the question, there are two methods given which can be used to reduce the noise in a set of data. I used file handling methods, since in question it was specified that we are required to read from log.txt .I wrote functions for both Muchiko and Sanchiko, and also a hybrid system which used Sanchiko first to remove highly erroneous readings, and then applied Muchiko to smooth out the data. For choosing which method was the best, I used a quantity in statistics called "variance", which basically quantifies how much variation is there in between values in a given dataset. I print the data set with the least variance as the best data(less noise).

#### Challenges faced
- Couldnt understand question properly, I feel like the question could have been more clearly worded. I didn't know whether to return a single value or the dataset which I got after applying the methods, and I didn't know how to choose the right method.


## Hard Dose
I tried attempting problems in hard dose, but I found them extremely hard, and it was not possible to attempt/learn about them in the given timeframe. So I did not attempt any hard problems

