from pathlib import Path
Path("output").mkdir(exist_ok=True)
Path("output/entry.txt").write_text("I do the small jobs right away and I tell you plainly what is done and what is still left", encoding="utf-8")



