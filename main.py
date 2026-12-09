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
    path = os.environ.get("PLAYBOOK_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
        os.chmod(directory, 0o755)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PLAYBOOK)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
