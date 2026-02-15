# Cyber-Activity-Risk-Analyzer
"Personalized Security Engine” : Day-4 challenge of python

# Challenge Overview 
This challenge is based on cyber activity risk analyzer that classifies the entered scores into different categories. This is built in python using loops,conditional statements, list, counters and indexing.
Additionally, the personalization rules are implemented based on the registration number.So that it gives different outputs for different users.

# Features 
1. Takes the registration number as input and extracts the last digit
2. Take multiple scores as input
3. Uses pre allocation method for creating a list
4. Reads the scores with the help of loop
5. Categories the scores into:
   - Low risk (0-30)
   - Medium risk (31-60)
   - High risk (61- 100)
   - Critical risk (>100)
   - Invalid input (if score is <0)
6. Counts the valid entries, ignored entries and the entries removed due to personalization.
7. Displays the output using list slicing

# Technologies used
- Python
- Loops
- conditional statements
- Lists
- Counters
- Indexing and list slicing

# Personalization Explanation
In this program, the personalization is done in two levels.
1. Registration number based personalization
   It extracts the last digit of the registration number.
   - If the D value is even, the Low Risk category is removed completely.
   - If the D value is odd, the Critical Risk category is removed completely.
2. Valid Count personalization
   The program checks the total number of valid scores.
   - If valid entries are more than 7, it displays “High Data Volume Detected”.
   - Else it shows “Normal Data Volume”.

# How it Works 
The program starts with asking the user to enter their registration number. The last digit of the number is used to personalize the program.
Then, it asks the user to enter the number of scores. Based on the number entered, a list is created through the pre-allocation method. A loop is used to read each score in the list.
Using the conditional statements each score is placed in its respective category. It also counts the valid, ignored and removed entries. Based on the personalization rule either the lower risk or critical risk has been removed completely from output. Also, if valid entries are greater than 7, it displays high volume detected.

# How to Run
1. Open the file main.py
2. Run the program in python
3. Enter the details that has been asked and check the outputs before and after the personalization rules applied.

# Learning Outcomes
Through this challenge, I have learned how to design a Python program using loops, conditional statements, counters, and how the pre-allocation method helps in storing the values using indexing. I also learned how to handle the invalid inputs and how to use the different counters at a time. Overall, this challenge improve my logical thinking and helped me how to implement personalization rule. 
