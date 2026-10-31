from linux_assistant_agent.schemas import ModelResponse


data = {
    "response": "Checking USB devices.",
    "commands": "lsusb"
}

result = ModelResponse.model_validate(data)

print(result)