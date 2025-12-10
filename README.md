# Algorithm Selection:

I chose to use the binary search for this project for a few reasons. Mainly, I think that actually binary search is an incredibly useful tactic whether you're into programming or not, and
it can often cut down tedious tasks that would normally take hours to complete. For instance, I was working on a personal project which kept crashing when I was attempting to launch it, and in 
this instance I didn't have access to a crash log. I figured that one or more of the files were broken somehow, so I deployed binary search to sytematically narrow in on one of the 
hundreds of files that I was working with that ended up being the culprit. This was greatly useful and is what inspired me to choose this algorithm.


##  Computational Thinking
A. Decomposition:

Here's a bit of a breakdown of my binary search plan, to better grasp the steps needed to execute it effectively.
- Take a sorted list and find the middle index
- Perform a comparison of the middle value with the target value
- Eliminate half of the search space depending on whether the target is greater or less than the middle value
- Repeat until it is either found or the whole data set has been searched
- Then in my case, count how many steps the algorithm took so that I can include a guessing game aspect


B. Pattern Recognition:

Binary search definitely has a consistent pattern that must be followed.
- You repeatedly check the middle value
- Maintain and repeat this key logic: if mid < target then search right, if mid > target then search left


C. Abstraction:

There are many thing that the user wont really have to worry about for their experience. Such as:
- No needed knowledge on the loop code logic
- No index calculations
- No sorting necessary
- No handling input complexities
This of course will be managed by using UI to simiplify input boxes into a straightforward user input. 
I also by default will auto sort inputted lists with simple python functions so that the user doesn't have to worry about that aspect.
Lastly, I will include expanations along the way so that although the user doesn't have to manage the complexities with the code, they can still grasp an understanding of the processes.


D. Algorithm design:

Input
- List of ints 
- Target val
- Optional guess of steps
- Autosort checkbox

Processing
- Verify input
- Sort list if sort is selected
- Perform binary search logic
- Count search steps taken
- Compare with user guess
- Choose proper sound effect depending on success/failure
- Generate explanation alongside results

Output
- Detailed algorithm explanation put on screen in steps
- Display comparision of guessed steps vs result
- Output sucess/failure sound effect depending on whether the search was successful or bad input was given





## Testing and Verification:

Right off the bat, I noticed my project was working well. Although as I scrolled down I noticed that this playback visual for my success sound effect was appearing on screen which I thought was definitely out of place.
Here's what it looked like:

![App Screenshot](audioscreenshot.png)

Since I was unfamiliar with gradle, I did some research with ChatGPT 5 and it explain that this was a common critique of gradle, and helped me to write some CSS that would allow me to hide 
this visual. 

Here's some screenshots on how it was applied:

![App Screenshot](cssaudio1.png)
![App Screenshot](cssaudio2.png)



Then I proceeded to test the main functionalities of my program. Here's how it functioned with some inputs:

Attempt 1:
Used the following input values:
List: 1, 3, 4, 7, 9, 10
Target: 7
Guess: 3

![App Screenshot](attempt1a.png)
![App Screenshot](attempt1b.png)

Result: Success, found in 3 steps and correctly validated guess


Attempt 2:
Used the following input vals:
List: 3, 6, 9, 12, 15, 18
Target: 14
Guess: 3

![App Screenshot](attempt2a.png)
![App Screenshot](attempt2b.png)

Result: Told user that the target is not among the list, as it should have


Attempt 3:
Used the following input vals:
List: 9, 1, 4, 3, 20
Target: 4
Guess: 2
Turned off auto-sort, then turned it back on

![App Screenshot](attempt3a.png)
![App Screenshot](attempt3b.png)

Result: With autosort off, instructed user to turn it on or sort list themselves. With autosort on, it proceeded as expected.



## Steps to Run:

- Choose a list of integers in the top left box
- Select a target integer among the list in the top right box
- Optionally enter a guess in the guess box below the latter two
- Under the guess box, select whether or not you want to auto sort the list
- Hit 'Run Binary Search' and observe results

## Hugging Space link:
https://huggingface.co/spaces/lukebaldastiqueensu/binary-search-visualizer

## Author & Acknowledgements
Luke Baldasti
ChatGPT 5.1 was used here to assist particularly with UI development and sound setup.
