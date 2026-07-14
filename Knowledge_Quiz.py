score = 0

print("===== General Knowledge Quiz =====")

# Question 1
answer = input("1. What is the capital of France? ").strip().lower()
if answer == "paris":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! Correct Answer: Paris")

# Question 2
answer = input("\n2. Which planet is known as the Red Planet? ").strip().lower()
if answer == "mars":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! Correct Answer: Mars")

# Question 3
answer = input("\n3. Who is known as the Father of Computers? ").strip().lower()
if answer == "charles babbage":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! Correct Answer: Charles Babbage")

print("\n==============================")
print(f"Your Final Score: {score}/3")

if score == 3:
    print("🏆 Excellent!")
elif score == 2:
    print("😊 Good Job!")
elif score == 1:
    print("🙂 Keep Practicing!")
else:
    print("📚 Better Luck Next Time!")