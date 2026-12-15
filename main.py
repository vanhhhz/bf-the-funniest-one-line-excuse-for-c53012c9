from pathlib import Path

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(
    "Sorry I'm late—I put my coffee on the roof of my car, remembered it, and felt so proud I locked my keys inside.\n",
    encoding="utf-8",
)
