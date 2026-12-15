from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    "Sorry I'm late—I put my coffee on the roof of my car, remembered it, and felt so proud I locked my keys inside.",
    encoding="utf-8",
)
