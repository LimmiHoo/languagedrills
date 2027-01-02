# === Stage 68: Обработка ошибок верхнего уровня ===
# Project: LanguageDrills
import sys


class AppExit(Exception):
    """Signal a clean application exit with a status code and message."""

    def __init__(self, code, message=None):
        super().__init__(message or "")
        self.code = code
        self.message = message

    def __str__(self):
        return self.message or f"exit({self.code})"


class UserInputError(Exception):
    """Raised when the user enters invalid data during a prompt."""

    def __init__(self, message):
        super().__init__(message)
        self.message = message


def prompt_choice(prompt, options):
    """Ask for a single letter from a set of options and validate it."""
    valid = {str(opt).lower() for opt in options}
    while True:
        try:
            raw = input(prompt).strip().lower()
        except EOFError:
            raise UserInputError("input closed before a choice was made")
        except KeyboardInterrupt:
            raise UserInputError("input cancelled")
        if raw in valid:
            return raw
        raise UserInputError(f"please choose one of {options}")


def prompt_number(prompt, minimum):
    """Ask for an integer no smaller than *minimum* and validate it."""
    while True:
        try:
            raw = input(prompt).strip()
        except EOFError:
            raise UserInputError("input closed before a value was entered")
        except KeyboardInterrupt:
            raise UserInputError("input cancelled")
        try:
            value = int(raw)
        except ValueError:
            raise UserInputError(f"that is not an integer, expected >= {minimum}")
        if value < minimum:
            raise UserInputError(f"value must be at least {minimum}")
        return value


def run_with_handling(entry_point):
    """Run *entry_point* and translate its exceptions into exit codes."""
    try:
        entry_point()
    except UserInputError as exc:
        print(f"input error: {exc.message}", file=sys.stderr)
        raise AppExit(1)
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        raise AppExit(2)
    except AppExit as exc:
        if exc.message:
            print(exc.message, file=sys.stderr)
        raise SystemExit(exc.code)
    except BrokenPipeError:
        raise AppExit(0)
    except Exception as exc:  # noqa: BLE001
        print(f"unexpected error: {exc}", file=sys.stderr)
        raise AppExit(70)
    else:
        raise SystemExit(0)


def main():
    print("LanguageDrills: choose a feature")
    prompt_choice("start with [w]ord, [p]hrase, [l]esson, [q]uit: ",
                  ["w", "p", "l", "q"])
    print("selection complete")


if __name__ == "__main__":
    run_with_handling(main)
