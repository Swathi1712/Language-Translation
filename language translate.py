from googletrans import Translator

# Language list
languages = {
    "1": {"name": "Tamil", "code": "ta"},
    "2": {"name": "Hindi", "code": "hi"},
    "3": {"name": "Malayalam", "code": "ml"},
    "4": {"name": "Telugu", "code": "te"},
    "5": {"name": "Urdu", "code": "ur"},
    "6": {"name": "English", "code": "en"},
}

# Show options
print("🎯 Choose language to translate to:")
for key, value in languages.items():
    print(f"{key}. {value['name']}")

choice = input("👉 Enter your choice (1-6): ")
if choice not in languages:
    print("❌ Invalid choice.")
    exit()

selected_lang = languages[choice]["code"]
text = input("✍️ Enter text in English: ")

# Translation
translator = Translator()
translated = translator.translate(text, dest=selected_lang)

print(f"✅ Translated ({languages[choice]['name']}):", translated.text)
