"""Save the Oversalted Soup entry writer."""

import os

ENTRY_LINES = [
    "1. Ladle 1 litre of broth into a jar, leaving vegetables in the pot; freeze it to season an unsalted stew.",
    "2. Replace it with 1 litre of boiling water, stir thoroughly, and return the soup to a simmer over medium heat.",
    "3. Stir in two potatoes cut into 1cm cubes, one chopped onion, and 2 cups of frozen peas or mixed vegetables.",
    "4. Simmer for 10 minutes, stirring twice, until the potato cubes are tender and the peas are piping hot throughout.",
    "5. Taste; if still too salty, repeat the broth-for-water swap with one mugful, simmer 2 minutes, and serve with bread.",
    "It works because removed broth carries salt away, and unsalted additions dilute the rest.",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(ENTRY_LINES) + "\n")


if __name__ == "__main__":
    main()
