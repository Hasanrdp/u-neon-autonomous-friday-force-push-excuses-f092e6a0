import hashlib
import os

EXPECTED_SHA256 = "1f2b8c898bfee1f744c5655b7a106d8e6b6aca8e33ef724c89d3a58955675ec8"
EXPECTED_BYTES = 152

LINE = (
    "Sorry, I force-pushed main this Friday because my next-token "
    "prediction gave 'git push --force' 0.98 and 'wait until Monday' "
    "didn't crack the top five."
)


def main():
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
