from collections import Counter
import re

try:
    filename = input("Enter the file name: ")

    with open(filename, "r") as file:
        lines = file.readlines()

    line_count = len(lines)

    if line_count <= 12:
        meeting_time = f"{line_count} AM"
    else:
        meeting_time = f"{line_count - 12} PM"

    text = " ".join(lines).lower()

    words = re.findall(r"[a-zA-Z]+", text)

    count = Counter(words)

    place = count.most_common(1)[0][0].capitalize()

    print("Meeting time:", meeting_time)
    print("Meeting place:", place + " Street")

except FileNotFoundError:
    print("File not found")
except Exception as e:
    print("Error:", e)