#!/usr/bin/env python3
"""Write one original inspired-by DIY perfume recipe to /output/entry.txt."""

import os
import tempfile

ENTRY = """Midnight Coffee Vanilla, inspired by Black Opium (original, 30g)
Weigh: black coffee CO2 1.20g; vanilla oleoresin 1.00g; jasmine absolute 0.40g; orange blossom absolute 0.40g; pear fragrance oil 0.30g; pink pepper oil 0.15g; patchouli oil 0.35g; cedarwood oil 0.30g; perfumer's alcohol 25.90g.
Coffee outweighs vanilla, so it opens dark and bitter; vanilla only rounds it, never dessert. Pear and pink pepper sparkle briefly, white flowers soften the heart, patchouli and cedar keep the base dry.
Steps: warm closed coffee and vanilla jars in lukewarm water 5 minutes. In a clean glass bottle add patchouli, cedar, coffee, vanilla; swirl. Add jasmine, orange blossom, pear, pink pepper, then alcohol. Cap, shake 1 minute.
Macerate 14 days dark, shaking daily, then cure 7 days untouched. If cloudy, chill overnight, filter once. Label with date.
Patch test: one spray inside elbow, wait 24 hours; skip if red, itchy or sore. Avoid eyes and broken skin, keep from flame, never ingest.
"""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise ValueError(f"entry length {len(text)} outside 1..{MAX_CHARS}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
