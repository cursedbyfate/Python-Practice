# --- Question 5: Extra Lives ---
# What I learned: Using int() on string numbers lets me add them to integer variables without crashing.
# How I thought: "3" was saved as text, so I had to convert it into an integer first before adding extra_lives.
# How I solved it: I used int(lives_text) + extra_lives to get 5 and printed total_lives.

lives_text = "3"
extra_lives = 2
total_lives = int(lives_text) + extra_lives
print(total_lives)

# --- Question 6: Rocket Boost ---
# What I learned: ** calculates exponents (powers), and * repeats a string multiple times.
# How I thought: I needed 3 to the power of 3 for the boost number, and "Zoom! " stamped 4 times for the sound effect.
# How I solved it: I wrote 3 ** 3 for boost and multiplied the string by 4 for sound, then printed both.

boost = 3 ** 3
sound = "Zoom !" * 4
print(boost)
print(sound)
