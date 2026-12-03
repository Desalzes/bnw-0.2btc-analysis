"""Reproduce the slogan transcription checks. Run with Python and Pillow."""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2] / "puzzles/btc-02-picture"
ROWS = (
    "black", "lives", "matter", "no justice no peace",
    "end police brutality", "stop killing us", "not one more",
)
# Rectangles in the upright crop. Each box isolates one occurrence of the
# required letter. Word and character indices are zero-based in its row.
GLYPHS = (
    [(0, 0, (138, 10, 162, 35))],
    [(0, 1, (143, 39, 153, 65))],
    [(0, 2, (138, 67, 163, 86)), (0, 3, (163, 67, 183, 86))],
    [(1, 5, (141, 95, 162, 121)), (3, 3, (278, 95, 296, 121))],
    [(1, 1, (141, 123, 160, 149))],
    [(1, 1, (142, 150, 157, 183)), (1, 4, (198, 150, 211, 183))],
    [(0, 0, (43, 184, 64, 207)), (1, 1, (138, 184, 159, 207))],
)


# Upright rectangles for the next printed letter in each selected word.
RIGHT_NEIGHBORS = (
    (162, 10, 179, 35), (154, 39, 175, 65), (163, 67, 183, 86),
    (162, 95, 180, 121), (162, 123, 177, 149), (157, 150, 179, 183),
    (159, 184, 178, 207),
)


def readings(word, index, lexicon):
    return {word[i:j] for i in range(index + 1)
            for j in range(index + 1, len(word) + 1) if word[i:j] in lexicon}


def ink_columns(gray, box, cutoff):
    left, top, right, bottom = box
    return {x for x in range(left, right)
            if any(gray.getpixel((x, y)) <= cutoff for y in range(top, bottom))}


def main():
    path = ROOT / "artifacts/puzzle.png"
    assert sha256(path.read_bytes()).hexdigest() == (
        "d0b04378f75d63997b8034ec2ef1bdd108178e4546de78237bd35abf4189a782"
    )
    gray = (Image.open(path).convert("L").crop((1105, 38, 1317, 432))
            .transpose(Image.Transpose.ROTATE_270))
    lexicon = set((ROOT / "harness/english.txt").read_text().split())
    assert len(lexicon) == 2048
    conditional = []
    uniform = []
    for row, letter, boxes in zip(ROWS, "bitcoin", GLYPHS):
        options = [(wi, i, readings(w, i, lexicon))
                   for wi, w in enumerate(row.split()) for i in range(len(w))]
        matches = [(wi, i, hits) for wi, i, hits in options if row.split()[wi][i] == letter]
        assert [(wi, i) for wi, i, _ in matches] == [(wi, i) for wi, i, _ in boxes]
        conditional.append(Fraction(sum(len(h) == 1 for _, _, h in matches), len(matches)))
        uniform.append(Fraction(sum(len(h) == 1 for _, _, h in options), len(options)))
    print("Unique answer in all rows, uniform letters:", prod(uniform))
    print("Unique answer in all rows, conditional on BITCOIN:", prod(conditional))

    seven = {word for word in lexicon if len(word) == 7}
    for label, rows in [("forward", ROWS), ("backward", ROWS[::-1])]:
        print(label, len(seven), sorted(w for w in seven if all(c in r for c, r in zip(w, rows))))

    for cutoff in (80, 105, 130):
        candidates = [[ink_columns(gray, box, cutoff) for _, _, box in boxes] for boxes in GLYPHS]
        support = [set.union(*options) for options in candidates]
        shared = set.intersection(*support)
        print("luminance <=", cutoff, "shared x:", sorted(shared))
        for i, (row, boxes, options) in enumerate(zip(ROWS, GLYPHS, candidates)):
            held_out = set.intersection(*(support[:i] + support[i + 1:]))
            choices = []
            for (wi, idx, _), ink in zip(boxes, options):
                word = row.split()[wi]
                if ink:
                    distance = min(abs(a - b) for a, b in product(held_out, ink))
                    choices.append((word, idx + 1, distance, sorted(readings(word, idx, lexicon))))
            print(i + 1, sorted(held_out), choices)

        right_lane = set.intersection(*(ink_columns(gray, box, cutoff) for box in RIGHT_NEIGHBORS))
        assert shared and right_lane
        neighbor_key = []
        extracted = []
        for row, boxes, options in zip(ROWS, GLYPHS, candidates):
            selected = [(wi, idx) for (wi, idx, _), ink in zip(boxes, options) if ink & shared]
            [(wi, idx)] = selected
            word = row.split()[wi]
            hits = readings(word, idx, lexicon)
            assert len(hits) == 1 and readings(word, idx + 1, lexicon) == hits
            extracted.append(next(iter(hits)))
            neighbor_key.append(word[idx + 1])
        print("Next-letter lane:", "".join(neighbor_key), sorted(right_lane), extracted)
    free = [slot for slot in range(1, 13) if slot not in (1, 3, 9, 11)]
    layouts = list(combinations(free, len(ROWS)))
    print("Four other positions occupied:", len(layouts), "layouts. Possible slots by row:",
          [sorted(set(column)) for column in zip(*layouts)])


if __name__ == "__main__":
    main()
