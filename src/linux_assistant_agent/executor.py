import shlex
import subprocess

from linux_assistant_agent.command_policy import check_command


def execute_command(command : str) -> None:

    allowed,reason = check_command(commands=command)

    if not allowed:
        print(f"Blocked :{reason}")
        return

    try:
        parts = shlex.split(command)

        result = subprocess.run(
            parts,
            capture_output=True,
            text=True,
            shell=False,
            check=False,
        )
        print(result.stdout , end="")

        if result.stderr:
            print(result.stderr,end="")

        print(f"Exit Code : {result.returncode}")

    except (ValueError, OSError, subprocess.TimeoutExpired) as error:
        print(f"Execution error: {error}")
