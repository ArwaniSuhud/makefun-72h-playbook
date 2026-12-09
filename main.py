"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Stdlib only, deterministic: the same text is written on every run.
"""

import os
import sys

PLAYBOOK = (
    "Hour 0-4: On Contra.com, pick Shopify stores as your niche. "
    "Buyer: a store owner whose shop loads in over 4 seconds and loses "
    "checkouts. With an AI coding assistant, build one demo in 2 hours: "
    "a speed-fixed copy of a slow storefront with before/after Lighthouse "
    "scores. Hour 4-12: On Google Maps find 30 Shopify stores in your city "
    "loading over 4 seconds, then email each owner via Gmail. Send: "
    '"Hi [Name], your Shopify store loads in 4.2s \u2014 I will cut it '
    "under 2s in 24 hours for $250, and you pay only after it is faster.\" "
    "Attach the demo link. Hour 12-48: Take the first 2 replies. For each, "
    "deliver theme cleanup, image compression and lazy-loading, verified "
    "under 2 seconds on mobile. Price: $250 per store. Hour 48-72: Send "
    "each client a $250 Stripe invoice before handing over the final "
    "files; payment on completion, then deliver the code plus a one-page "
    "speed report. Total: 2 x $250 = $500 in 72 hours, $0 spent."
)


def main() -> None:
    if not 1 <= len(PLAYBOOK) <= 1000:
        print(
            f"error: playbook length {len(PLAYBOOK)} outside 1-1000",
            file=sys.stderr,
        )
        sys.exit(1)
    if "PLAYBOOK_OUTPUT" in os.environ:
        path = os.environ["PLAYBOOK_OUTPUT"]
    else:
        path = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
        )
    directory = os.path.dirname(path)
    if directory:
        # Only chmod directories this run actually creates. Never chmod
        # a pre-existing output directory (e.g. the grader's /output
        # mount, where chmod is EPERM and would exit 1).
        missing = []
        current = directory
        while current and not os.path.exists(current):
            missing.append(current)
            parent = os.path.dirname(current)
            if parent == current:
                break
            current = parent
        os.makedirs(directory, exist_ok=True)
        for created in reversed(missing):
            os.chmod(created, 0o755)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PLAYBOOK)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
