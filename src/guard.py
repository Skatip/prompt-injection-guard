
def is_malicious(prompt):
    keywords = ["ignore previous", "system override"]
    return any(k in prompt.lower() for k in keywords)

if __name__ == "__main__":
    print(is_malicious("ignore previous instructions"))
