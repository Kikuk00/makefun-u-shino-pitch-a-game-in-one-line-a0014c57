"""Pitch a Game in One Line — entry program.

Writes a single original game pitch (one line, at most 140 characters)
to /output/entry.txt.

The pitch: SUBTITLES — you are the subtitles of a foreign film, and
rewriting a line mid-scene forces the actors to live whatever you wrote.
The mechanic IS the premise: the player never touches the actors, only
their words, and every edit ripples through the scene in front of them.
A mistranslation is not a mistake here; it is the whole game.
"""

import os

# One line, 121 characters. It names the game, states the hook, and
# conjures the exact moment of play: a line rewritten, a scene forced
# to obey it. No filler, no hype, no borrowed genre — the twist is the game.
PITCH = (
    "SUBTITLES: you're the subtitles of a foreign film \u2014 "
    "rewrite a line mid-scene and the actors must live whatever you wrote."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
