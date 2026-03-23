"""
Smart Input Program
Assignment Date: 12-02-2026
Description: Build a Python program that takes name, age, hobby
and prints a personalized message while categorizing age using conditionals.
"""


def categorize_age(age):
    """Categorize age into groups and return category with a message."""
    if age < 0:
        return "Invalid", "Age cannot be negative!"
    elif age <= 12:
        return "Child", "You're a young explorer! Keep learning and having fun! 🌟"
    elif age <= 17:
        return "Teenager", "Teenage years are exciting! Make the most of them! 🚀"
    elif age <= 24:
        return "Young Adult", "The world is your oyster! Chase your dreams! 💪"
    elif age <= 59:
        return "Adult", "You're in the prime of your life! Keep going strong! 🏆"
    elif age <= 79:
        return "Senior", "Experience is your greatest asset! Enjoy every moment! 🌅"
    else:
        return "Elder", "You've seen it all! Your wisdom is invaluable! 👑"


def get_hobby_response(hobby):
    """Generate a personalized response based on the hobby."""
    hobby_lower = hobby.lower().strip()

    hobby_responses = {
        "reading": "📚 Reading expands your mind! Keep turning those pages!",
        "gaming": "🎮 Gaming sharpens your reflexes and problem-solving skills!",
        "cooking": "🍳 Cooking is an art! You must create delicious masterpieces!",
        "sports": "⚽ Staying active is amazing! Sports keep you fit and energized!",
        "music": "🎵 Music touches the soul! Keep making beautiful melodies!",
        "painting": "🎨 Painting brings imagination to life! What a creative hobby!",
        "dancing": "💃 Dancing is pure joy and expression! Keep grooving!",
        "coding": "💻 Coding is the superpower of the future! Great choice!",
        "photography": "📸 Capturing moments is a gift! Keep clicking beautiful shots!",
        "traveling": "✈️ Traveling broadens your horizons! Explore the world!",
        "writing": "✍️ Writing is powerful! Your words can change the world!",
        "swimming": "🏊 Swimming is great for body and mind! Keep diving in!",
        "yoga": "🧘 Yoga brings peace and balance! Namaste!",
        "gardening": "🌱 Growing things is therapeutic! Keep making the world greener!",
        "cycling": "🚴 Cycling is freedom on two wheels! Pedal on!",
    }

    for key, response in hobby_responses.items():
        if key in hobby_lower:
            return response

    return f"🌈 {hobby} sounds like an amazing hobby! Keep pursuing your passion!"


def main():
    print("=" * 55)
    print("       🎯  SMART INPUT PROGRAM  🎯")
    print("=" * 55)

    # Get user inputs
    print("\n📝 Please enter your details:\n")

    name = input("   👤 Your Name: ").strip()
    while not name:
        print("   ⚠️ Name cannot be empty!")
        name = input("   👤 Your Name: ").strip()

    while True:
        try:
            age = int(input("   🎂 Your Age: ").strip())
            if age < 0 or age > 150:
                print("   ⚠️ Please enter a valid age (0-150).")
                continue
            break
        except ValueError:
            print("   ⚠️ Please enter a valid number for age.")

    hobby = input("   🎯 Your Hobby: ").strip()
    while not hobby:
        print("   ⚠️ Hobby cannot be empty!")
        hobby = input("   🎯 Your Hobby: ").strip()

    # Process and display results
    category, age_message = categorize_age(age)
    hobby_response = get_hobby_response(hobby)

    print("\n" + "=" * 55)
    print("       📋  YOUR PERSONALIZED PROFILE  📋")
    print("=" * 55)

    print(f"""
    Hello, {name}! 👋

    Here's what we know about you:
    ────────────────────────────────────────
    📛 Name     : {name}
    🎂 Age      : {age} years old
    📂 Category : {category}
    🎯 Hobby    : {hobby}
    ────────────────────────────────────────

    💬 Age Message:
       {age_message}

    💬 Hobby Message:
       {hobby_response}

    ✨ Keep being awesome, {name}! ✨
    """)

    print("=" * 55)


if __name__ == "__main__":
    main()
