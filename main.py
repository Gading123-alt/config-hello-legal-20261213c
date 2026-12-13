import os
import pathlib

TEXT = (
    "HELLO_WORLD_MODE=production needed 399 lines of YAML because Legal "
    "ruled an unapproved greeting a $4,999 liability; Priya signed the "
    "waiver at 2:14 a.m., clicked [Approve] [Also approve], and it printed "
    "'hello world' to an empty room that now owes Compliance a thank-you note."
)


def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
