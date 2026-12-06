# --- Question 3: The Treasure Chest ---
# What I learned: Python cannot add text (str) and numbers (int) directly, so I need int() to turn number-text into a real math number.
# How I thought: "50" had quotes around it, so Python saw it as text instead of a number. I needed to peel off the quotes before adding the bonus.
# How I solved it: I wrapped coins_text inside int() to turn it into 50, added bonus (25), and printed total_coins.

coins_text = "50"
bonus = 25
total_coins = int(coins_text) + bonus
print(total_coins)

# --- Question 4: Boss Victory ---
# What I learned: Two stars (**) calculates powers (exponents), while one star (*) used on text repeats the words like a stamp.
# How I thought: I needed two separate calculations—one for 2 to the power of 4, and another to repeat "Win! " three times in a row.
# How I solved it: I used 2 ** 4 for the power variable and "Win! " * 3 for the cheer variable, then printed both.

power = 2 ** 4
cheer = "Win! " * 3
print(power)
print(cheer)