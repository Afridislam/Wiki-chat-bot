import re

def format_assistant_style(title, extract, link):
    first = extract.split('\n')[0]
    if len(first) > 350:
        first = first[:350].rsplit('.', 1)[0] + '.'

    facts = []
    years = re.findall(r'\b(1[5-9]\d{2}|20\d{2})\b', extract)
    if years:
        facts.append(f"প্রাসঙ্গিক বছর: {', '.join(sorted(set(years)))}")

    km = re.search(r'(\d+(\.\d+)?)\s*(কিমি|কিলোমিটার|km|মিটার|m)', extract)
    if km:
        facts.append(f"দৈর্ঘ্য/মাপ: {km.group(0)}")

    out = []
    out.append(f"{title} — সংক্ষেপে:\n")
    out.append(first + "\n")

    if facts:
        out.append("Key facts:")
        for f in facts:
            out.append(f"- {f}")
        out.append("")

    out.append(f"সূত্র: {link}")
    out.append("বিশ্বাসযোগ্যতা: উইকিপিডিয়া-ভিত্তিক।")

    return "\n".join(out)
