from linux_assistant_agent.api_client import generate_response
from linux_assistant_agent.command_policy import check_command
from linux_assistant_agent.executor import execute_command


def handle_request(request: str) -> None:
    result = generate_response(request)

    print(f"\nAssistant : {result.response}")

    # if not result.commands:
    #     print("No Commands to execute")
    #     return
    
    for command in result.commands:
        print(f"\n$ {command}")
        execute_command(command)