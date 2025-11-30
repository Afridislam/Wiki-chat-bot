def get_current_topic(mem):
    return mem.get("last_topic")

def set_current_topic(mem, topic):
    mem["last_topic"] = topic
