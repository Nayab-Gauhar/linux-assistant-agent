import shlex

BLOCKED_COMMANDS = {
    "rm",
    "rmdir",
    "shred",
    "mkfs",
    "fdisk",
    "parted",
    "wipefs",
    "dd",
    "shutdown",
    "reboot",
    "poweroff",
    "halt",
    "init",
}

def check_command(commands : str) -> tuple[bool,str]:
    try:
        parts = shlex.split(commands)
    except ValueError:
        return False,"Invalid Command syntax"
    
    if not parts:
        return False,"Empty commands"

    executable = parts[0].rsplit("/",1)[-1]

    if executable in BLOCKED_COMMANDS:
        return False,f"Blocked dangerous command {executable}"

    return True,"Command passed!!"
