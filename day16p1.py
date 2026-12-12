#File I/O...

import csv
import re

def main():
	print(short("day16p1.txt"))

def total_min(t):
	match = re.fullmatch(r"(?:(\d+)h)?\s*(?:(\d+)m)?", t)
	if match:
		hour = int(match.group(1) or 0)
		minutes = int(match.group(2) or 0)
		return (hour*60 + minutes) or None
	else:
		return None

def short(filepath: str):
	with open(filepath, "r", encoding= "utf-8") as file:
		total = {}
		for line in file:
			match = re.search(r"^\[\d{4}-\d{1,2}-\d{1,2}\]\s*(.+?)\s+-\s+(.+)$", line.strip())
			if not match:
				continue
			subject = match.group(1)
			time = match.group(2)
			minutes = total_min(time)
			subject = subject.strip().title()
			if minutes != None:
				total[subject] = total.get(subject, 0) + minutes

		return sorted(total.items(), key= lambda item: (-item[1],item[0]))

if __name__ == "__main__":
	main()
