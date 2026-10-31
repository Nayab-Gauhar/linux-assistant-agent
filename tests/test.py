import httpx

# response = httpx.get("https://httpbin.org/get")

# response = httpx.post(
#     "https://httpbin.org/post",
#     json={"request": "Show connected USB devices."}
# )
with httpx.Client(base_url="https://httpbin.org",timeout=30.0) as client:
    response = client.post("/status/401",json={"request": "Show connected USB devices."})

print(response.raise_for_status())
print(response.json())