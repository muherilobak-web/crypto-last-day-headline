# Writes the headline for crypto's last day to entry.txt.
# Deterministic: the same headline, byte for byte, on every run.
import os
import sys
import tempfile

HEADLINE = "Crypto Is Over, Last Believer Tells Reporter: 'I Just Liked the Little Coin Picture on My Phone'"


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = HEADLINE.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
