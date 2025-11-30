import os, json, socket
from datetime import datetime

MEM_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "bot_memory.json")

def ensure_data_dir():
    d = os.path.dirname(MEM_PATH)
    os.makedirs(d, exist_ok=True)

def load_memory():
    ensure_data_dir()
    if os.path.exists(MEM_PATH):
        try:
            with open(MEM_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {"name": None, "last_topic": None, "conversations": []}
    else:
        mem = {"name": None, "last_topic": None, "conversations": []}
        save_memory(mem)
        return mem

def save_memory(mem):
    ensure_data_dir()
    with open(MEM_PATH, "w", encoding="utf-8") as f:
        json.dump(mem, f, ensure_ascii=False, indent=2)

def has_internet(host="8.8.8.8", port=53, timeout=2):
    try:
        socket.setdefaulttimeout(timeout)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        s.close()
        return True
    except Exception:
        return False

def add_conversation(mem, user, bot):
    entry = {"time": datetime.utcnow().isoformat(), "user": user, "bot": bot}
    mem.setdefault("conversations", []).append(entry)
    if len(mem["conversations"]) > 200:
        mem["conversations"] = mem["conversations"][-200:]
    save_memory(mem)
