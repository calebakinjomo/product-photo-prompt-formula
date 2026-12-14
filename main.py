"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt as a single line, under 120 words.

Deterministic: no network, no randomness, no clock. The entry text is
a fixed string, so every run produces byte-identical output.
"""

import os
import tempfile

ENTRY = (
    "FORMULA: Studio e-commerce photo: [PRODUCT], [COLOUR] [MATERIAL], "
    "centred on [SURFACE] against [BACKGROUND], [LIGHTING], soft shadow "
    "beneath, [ANGLE], [LENS], shallow depth of field, [STYLE], [PROP], "
    "sharp, true colour, no text. EXAMPLE: Studio e-commerce photo: sage "
    "ceramic mug, soft-green matte stoneware, centred on pale oak against "
    "a warm-white seamless backdrop, soft diffused window light from the "
    "left, soft shadow beneath, 45\u00b0 three-quarter angle, 85mm lens, "
    "shallow depth of field, minimal Scandinavian style, eucalyptus sprig "
    "beside it, sharp, true colour, no text."
)


def validate_entry() -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    assert 1 <= len(ENTRY) <= 780, "entry must be 1-780 characters"
    assert len(ENTRY.split()) < 120, "entry must be under 120 words"
    # The gate reads one line; an embedded newline would split the entry.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"


def main() -> int:
    validate_entry()

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Atomic write: mkstemp leaves mode 0600, and the grader reads as
    # another user, so chmod the temp file 0644 BEFORE os.replace.
    # Never chmod /output itself (the grader runs as uid 65534 and
    # chmod on the directory fails EPERM).
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, entry_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Belt and braces: the final file must be world-readable.
    os.chmod(entry_path, 0o644)
    # Verify what actually landed: read the file back and confirm it is
    # exactly the validated entry, one line, world-readable. A silent
    # short write or a wrong mode would otherwise pass unnoticed.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written entry does not match ENTRY"
    assert oct(os.stat(entry_path).st_mode & 0o777) == "0o644", (
        "entry.txt must be mode 0644"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
