"""Run the test questions and write test_report.md with the real answers."""
from src.chatbot import Chatbot, FALLBACK

# (question, expected answer, text that must appear in the actual answer)
TESTS = [
    ("What courses are available?", "B.Tech, MBA, MCA", "MCA"),
    ("Which programs can students study?", "B.Tech, MBA, MCA", "MBA"),
    ("What is the admission process?", "Online application, entrance exam, counselling, verification", "entrance"),
    ("Explain the admission procedure.", "Same as admission process", "entrance"),
    ("What is the admission eligibility for Computer Science?", "10+2 with Physics and Maths, 60%, entrance score", "60"),
    ("Does the college provide hostel facilities?", "Yes, separate hostels", "hostel"),
    ("Does the institution help students find jobs?", "Placement assistance", "placement"),
    ("What facilities does the college offer?", "Library, labs, sports ground and more", "library"),
    ("What is the weather today?", FALLBACK, FALLBACK),
    ("What scholarships are available?", FALLBACK, FALLBACK),
    ("What is the hostel fee?", FALLBACK, FALLBACK),
    ("What is the hostel fee for international students?", FALLBACK, FALLBACK),
]

bot = Chatbot()
lines = [
    "# Test report", "",
    "Status is an automatic keyword check. Grounded is filled in after reading each answer against its source rows.", "",
    "| # | Question | Expected | Actual | Source rows | Status | Grounded |",
    "|---|---|---|---|---|---|---|",
]
passed = 0
for n, (question, expected, must) in enumerate(TESTS, 1):
    result = bot.ask(question)
    actual = " ".join(result["answer"].split()).replace("|", "/")
    ok = must.lower() in actual.lower()
    passed += ok
    rows = ", ".join(str(s["source_row"]) for s in result["sources"]) or "-"
    lines.append(f"| {n} | {question} | {expected} | {actual} | {rows} | {'Pass' if ok else 'Fail'} | (verify) |")
    print(n, "Pass" if ok else "FAIL", question)
lines += ["", f"Passed: {passed}/{len(TESTS)}"]
with open("test_report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
