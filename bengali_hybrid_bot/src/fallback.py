def human_reply(text):
    t = text.lower()
    if "কেমন আছ" in t:
        return "আমি ভালো আছি! তুমি কেমন আছো?"
    if "ভালোবাসি" in t:
        return "ধন্যবাদ! তোমার কথায় ভালো লাগলো 😊"
    if "হাই" in t or "হ্যালো" in t or "hello" in t or "hi" in t:
        return "হ্যালো! কীভাবে সাহায্য করতে পারি?"
    return "আমি কথাটা ঠিক বুঝতে পারিনি—আরও পরিষ্কার করে বলবে?"
