"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "2ba18d5534bdeb5f9ec91bc7a2489b4f"
GRADE_HASH = "e2c283b3c6b06e60465d288011fe00c6122bd4af65854e0386a7064d27cffc12"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
