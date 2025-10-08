"""
Author: Blalock, William.
Date: 9/22/25
File:Lab0_starter_code(done).py
Description: a mix of diffrent programs, run one by one.
"""

# Main starting point for you user made functions
def main():
   shape()
   variable()
   periodic_table()
   beautiful_day()
   name_and_age()
   snowperson()

   num1 = input ('What is number 1?   ')
   num2 = input ('What is number 2?   ')
   compare = comparison(num1, num2)
   print(compare)

   word_chain(input('Player 1 please input a word: '))
   my_snowperson()

#DONE
def shape():
   """Function to print a shape."""
 
   print('   *\n  ***\n *****\n*******\n *****\n  ***\n   *') 

#TODO
def variable():
   """Prompts user for a value, then prints that with 'I programmed this!' under that"""
   value= input("Whats the value? ") 
   print("The value is", value, end=". \n")
   print("I programmed this", end= '!')

#TODO
def periodic_table():
   """Function to print periodic table elements using non-ASCII Characters."""

   print('\n\u250C\u2500\u2500\u2500\u2500\u2500\u2510')
   print('\u2502  1  \u2502')
   print('\u2502  H  \u2502')
   print('\u2514\u2500\u2500\u2500\u2500\u2500\u2518 \n')

   print('\u250C\u2500\u2500\u2500\u2500\u2500\u2510')
   print('\u2502  3  \u2502')
   print('\u2502  LI \u2502')
   print('\u2514\u2500\u2500\u2500\u2500\u2500\u2518 \n')

   print('\u250C\u2500\u2500\u2500\u2500\u2500\u2510')
   print('\u2502  11 \u2502')
   print('\u2502  NA \u2502')
   print('\u2514\u2500\u2500\u2500\u2500\u2500\u2518 \n')

   print('\u250C\u2500\u2500\u2500\u2500\u2500\u2510')
   print('\u2502  19 \u2502')
   print('\u2502  K  \u2502')
   print('\u2514\u2500\u2500\u2500\u2500\u2500\u2518 \n')

#TODO
def beautiful_day():
   """User inputs the last line first, and then it prints the poem with the users input last"""
   A = input("\n\nlast line?   ")

   print ('"Its a beautiful day outside.')

   print('The birds are singing, the flowers are blooming...')

   print('On days like these. kids like you...')

   print(A)

#TODO
"""Asks for users first, middle, last name and age,"""
def name_and_age():
   Name = input("\nWhat is your first name?   ")

   Middle_name = input ("What is your middle name?   ")

   Last_name = input("What is your last name?   ")

   age = input("What is your age?   ")

   age = int(age) * 7

   print ("My name is", Name, Middle_name, Last_name, "and i am", age, "in dog years")

#TODO
def snowperson():
   """Displays a snowman when ran, in ASCII only."""
   print("""          _____
         |     |
         |     |
         |     |
        - ------ -
         *-----*
        *--0-0--*
        *---v---*
        *-\___/-*
         *-----*
          *****
        *---+---*
      *-----------*
     *------+------*
    *----------------*
   *--------+--------*
   *-----------------*
    *--------------*
     *------------*
       ***********""") 

 
#TODO
def comparison(comp1, comp2):
   """
   Compare the two ints taken in and return the result.
   args:
     comp1: First int for comparison
     comp2: Second int for comparison

   return:
     compared: result of comparison
   """

   if comp1 > comp2:
     print(   1   )
     
   if comp1 < comp2:
     print(   -1   )

   if comp1 == comp2:
     print(   0   )


def word_chain(play1_word):
   """
   1. If player_1's last letter is player_2's first letter, it repeats unti its false
   2. This program uses if to do most of the work, by comparing values
   3. if player_1's last letter is not player_2's first letter, player_2 wins, and vice versa
   4. The return statement stops the program.
   5. player_1 enters a word, then player_2 does the same, then they are compared.
   """
   play2_word = input('Player 2 please input a word: ')

   if play1_word[-1] == play2_word[0]:
     play1_word = input('Player 1 please input a word: ')
     if play2_word[-1] == play1_word[0]:
         word_chain(play1_word)
     else:
         print('Sorry player 1\nGAME OVER')
         return
   else:
     print('Sorry player 2\nGAME OVER')
     return

def my_snowperson():
   """My funny little snowman, prints when ran"""
   print("        \u250C\u2500\u2500\u2510\n        \u2502  \u2502 \n       ~(^v^)~\n       *-----*\n      *-------*\n     *---------*\n     *---------*\n      *-------*")
  

# Starts the program using the main function
main()
