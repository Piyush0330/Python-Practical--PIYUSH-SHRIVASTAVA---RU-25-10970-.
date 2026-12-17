
# Unit 4 - Question 4.1
# Log Analyzer using File Handling

from datetime import datetime
from collections import Counter
import re

logs = [
    "2026-12-01 10:00:00 INFO Server started",
    "2026-12-01 10:05:00 WARNING Low memory",
    "2026-12-01 10:10:00 ERROR Connection failed",
    "2026-12-01 10:15:00 INFO User logged in",
    "2026-12-01 10:20:00 INFO Request received"
]

for i in range(15):
    logs.append(
        f"2026-12-01 11:{i:02d}:00 INFO User request processed"
    )

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

with open("server.log", "r") as file:
    data = file.readlines()

total_lines = len(data)
total_words = 0
total_characters = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_count = Counter()

for line in data:
    total_words += len(line.split())
    total_characters += len(line)

    for level in severity:
        if level in line:
            severity[level] += 1

    words = re.findall(r"[A-Za-z]+", line.lower())
    word_count.update(words)

print("\n--- LOG ANALYSIS ---")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

for level, count in severity.items():
    print(level, ":", count)

print("\nTop 5 Frequent Words:")
for word, count in word_count.most_common(5):
    print(word, ":", count)

with open("report.txt", "w") as file:
    file.write("SERVER LOG REPORT\n")
    file.write("=================\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\nTop 5 Words:\n")
    for word, count in word_count.most_common(5):
        file.write(f"{word}: {count}\n")

with open("audit.txt", "a") as file:
    file.write("Executed: " + str(datetime.now()) + "\n")

print("\nFiles created successfully!")
