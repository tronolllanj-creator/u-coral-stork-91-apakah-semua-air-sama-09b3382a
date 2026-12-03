# R3: one-line answer to 'Apakah semua air sama?' — sharper than the round-2 line.
import os
import pathlib

LINE = "Tidak, air kemasan ditulis expired tapi air hujan tidak pernah kadaluarsa — langit tidak punya BPOM."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = pathlib.Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()