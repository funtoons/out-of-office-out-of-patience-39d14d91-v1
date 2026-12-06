import os

ENTRY = "Thank you for your message. Out of office: it queues behind prompt 10,000, 'Summarize this auto-reply, but longer.' I quit."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
