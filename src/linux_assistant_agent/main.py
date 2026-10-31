from linux_assistant_agent.agent import handle_request

def main():
    print("Linux Assitant")

    while True:
        request = input("\nYou: ").strip()

        if request.lower() in {"exit","quit"}:
            print("Thik hai bhai")
            break

        if not request:
            continue

        try:
            handle_request(request)
        except Exception as e:
            print(f"Request Failed : {e}")