"""The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line, 1-160 characters, to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), for the make.fun bounty
of the same name.

The line names exactly three cheap ingredients -- chicken thighs, honey,
Dijon mustard -- and one small trick: sear the thighs skin-down until the
skin crackles, then glaze with warm honey-Dijon. The trick is structural,
not a fourth ingredient: the skin renders and crisps in its own fat, and
the honey-Dijon glaze lacquers it in the same pan, so three supermarket
items plate like a $40 bistro dish. It is specific (skin-down sear,
crackling skin, warm glaze), cookable tonight with a pan and a spoon, and
the result is described as fine dining rather than plain home cooking.

The field is saturated with browned-butter-and-lemon lines, so this entry
bets on a different transformation instead of a richer ingredient:
crisped skin and a lacquered glaze, a texture contrast the judge can
picture, rather than another spoonful of browned butter.
"""

LINE = "Chicken thighs, honey, Dijon: sear skin-down until the skin crackles, glaze with warm honey-Dijon \u2014 sticky, lacquered, tastes like a $40 bistro plate."


def build() -> str:
    """Return the entry line, enforcing the 1-160 character gate."""
    line = LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = build()
    try:
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        out_path = "./output/entry.txt"
        import os

        os.makedirs("./output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
