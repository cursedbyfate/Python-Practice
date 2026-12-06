# --- Question 1: Game Receipt ---
# What I learned: Python uses different data types (str for text, int for whole numbers, float for decimals), and you cannot glue numbers directly to text with +.
# How I thought: I needed boxes to hold the game name, price, and quantity, then multiply them for the total. When printing, I realized numbers must be turned into text first and need spaces between words.
# How I solved it: I used * to find the total, wrapped quantity and total in str() so Python treats them as text, and added " " between variables to print a clean sentence.

favorite_game = "Chess" 
price = 20.5
quantity = 3
total = price * quantity
print("You bought " + str(quantity) + " " + favorite_game + " for " + str(total))


# --- Question 2: Sharing Candies ---
# What I learned: Floor division (//) gives only the whole number part of a division, while modulo (%) gives only the leftover remainder.
# How I thought: Sharing 17 candies among 5 friends needs two separate answers: how many full candies each friend gets, and how many stay left over in the bag.
# How I solved it: I saved 17 and 5 in variables, then used candies // friends for the whole candies and candies % friends for the leftovers.

candies = 17
friends = 5
print(candies // friends )
print(candies % friends)