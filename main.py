import os  # stdlib only; the sandbox has no network

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

file_path = os.path.join(output_dir, "entry.txt")
text = "Beda lah, air mahal rasanya berasa kaya, air ledeng berasa azab."

with open(file_path, "w", encoding="utf-8", newline="") as f:
    f.write(text)
