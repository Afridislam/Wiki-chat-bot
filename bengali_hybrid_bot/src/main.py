from utils import load_memory, save_memory, has_internet, add_conversation
from wiki_fetcher import fetch_wikipedia_summary
from weather_fetcher import geocode_city, fetch_current_weather
from formatter import format_assistant_style
from conversation import get_current_topic, set_current_topic
from fallback import human_reply

def extract_city(text):
    if "ঢাকা" in text:
        return "Dhaka"
    parts = text.split()
    return parts[-1]

def main():
    mem = load_memory()
    print("Bot: হ্যালো! 😊 কীভাবে সাহায্য করতে পারি? (exit লিখলে বন্ধ হবে)")

    while True:
        user = input("You: ").strip()
        if user.lower() in ["exit", "quit", "bye"]:
            print("Bot: বিদায়! আবার আসবে।")
            break

        low = user.lower()

        # Weather
        if any(w in low for w in ["আবহাওয়া", "weather", "ওয়েদার"]):
            if not has_internet():
                bot = "ইন্টারনেট নেই — আবহাওয়া আনতে পারছি না।"
                print("Bot:", bot)
                add_conversation(mem, user, bot)
                continue

            city = extract_city(user) or "Dhaka"
            coords = geocode_city(city)
            if not coords:
                bot = "শহরের নাম ঠিক বুঝতে পারলাম না।"
                print("Bot:", bot)
                add_conversation(mem, user, bot)
                continue

            cw = fetch_current_weather(coords[0], coords[1])
            if cw:
                temp = cw["temperature"]
                wind = cw["windspeed"]
                bot = f"{city} এর বর্তমান আবহাওয়া:\n- তাপমাত্রা: {temp}°C\n- বাতাস: {wind} m/s"
            else:
                bot = "আবহাওয়ার ডাটা আনতে সমস্যা হয়েছে।"

            print("Bot:", bot)
            add_conversation(mem, user, bot)
            continue

        # Follow-up
        if low in ["এটার ব্যাপারে আরো বলো", "আরো বলো"]:
            topic = get_current_topic(mem)
            if topic:
                bot = format_assistant_style(topic["title"], topic["extract"], topic["link"])
            else:
                bot = "আগে কোন বিষয় নিয়ে কথা হচ্ছিল বুঝতে পারলাম না।"

            print(bot)
            add_conversation(mem, user, bot)
            continue

        # Chit-chat
        if any(x in low for x in ["কেমন আছ", "ভালোবাসি", "হ্যালো", "hello", "hi"]):
            bot = human_reply(user)
            print("Bot:", bot)
            add_conversation(mem, user, bot)
            continue

        # Wikipedia
        if not has_internet():
            bot = "ইন্টারনেট নেই — উইকিপিডিয়ার তথ্য দিতে পারছি না।"
            print("Bot:", bot)
            add_conversation(mem, user, bot)
            continue

        wiki = fetch_wikipedia_summary(user)
        if wiki:
            set_current_topic(mem, wiki)
            bot = format_assistant_style(wiki["title"], wiki["extract"], wiki["link"])
        else:
            bot = "উইকিপিডিয়াতে এই বিষয়ে কিছু পাইনি।"

        print(bot)
        add_conversation(mem, user, bot)

if __name__ == "__main__":
    main()
