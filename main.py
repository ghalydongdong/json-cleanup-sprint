"""Write the judged entry text: a Node.js 22 JSON-cleanup program."""

import os

ENTRY = """// JSON cleanup: keep first record per id, sort by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

// One pass: set only when unseen, so the first record wins
// and later duplicates (even with different data) are dropped.
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids as numbers (never strings), so negatives and
// large safe integers order correctly. Records are kept whole,
// so every field is preserved; [] in gives [] out.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
