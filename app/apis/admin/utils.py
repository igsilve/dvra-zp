import shlex
import subprocess


def get_disk_usage(parameters: str = ""):
    # Never build a shell command from user input. Run with an argument list and
    # shell=False, and only accept explicit, validated path arguments (no options,
    # no shell metacharacters) so user input cannot inject additional commands.
    args = ["df", "-h"]
    for tok in shlex.split(parameters or ""):
        if tok.startswith("-"):
            continue
        if any(c in tok for c in ";|&$`<>()\n\\") or ".." in tok:
            continue
        args.append(tok)

    try:
        result = subprocess.run(
            args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=False,
            timeout=5,
        )
        usage = result.stdout.strip().decode()
    except Exception:
        raise Exception("An unexpected error was observed")

    return usage
