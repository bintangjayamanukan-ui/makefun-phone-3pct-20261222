"""Your Phone at 3%: one dying line, at most 140 characters."""

LINE = (
    "3% left, so a confession: Maps said 'you're almost there' "
    "because I pitied you. The charger's 40 minutes away. Bye forever."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    import os

    # Primary path required by the grader; local fallbacks only if
    # /output cannot be created or written (e.g. a dev machine).
    for target in ("/output/entry.txt", "output/entry.txt", "entry.txt"):
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
