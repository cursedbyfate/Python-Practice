# --- Question 7: Level-Up Score ---
# What I learned: A variable can update its own value by putting the same variable name on both sides of the = sign.
# How I thought: I started score at 100, then needed Python to check the old score, add 50, and save the new total back into score.
# How I solved it: I wrote score = score + 50 to update the box and printed score to get 150.

score = 100
score = score + 50 
print(score)

# --- Question 8: Smoothie Price ---
# What I learned: float() turns decimal number-text into a real decimal number, and type() shows what data type is inside a box.
# How I thought: "8.5" had quotes and a decimal point, so int() wouldn't work—I needed float() to peel off the quotes before adding 2.
# How I solved it: I converted drink_price with float(drink_price), added 2, and used print() and type() to check the result.

drink_price = "8.5"
real_price = float(drink_price) + 2
print(real_price)
print(type(real_price))
