
from pathlib import Path

def load_text(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    text = path.read_text(encoding="utf-8")

    return text


if __name__ == "__main__":
    file_path = "data/sample_policies/sample_health_policy.txt"

    policy_text = load_text(file_path)

    print("Policy loaded successfully!")
    print("Total characters:", len(policy_text))
    print("\nExtracted Policy Content:\n")
    print(policy_text)
