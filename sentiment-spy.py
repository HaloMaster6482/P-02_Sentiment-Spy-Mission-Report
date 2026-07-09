import time
import re
from textblob import TextBlob
from colorama import Fore, Style, init

init(autoreset=True)


def show_processing_animation():
    """Displays a simple spy-themed loading animation while analyzing sentiment."""
    print("Analyzing", end="", flush=True)
    for _ in range(3):
        time.sleep(0.3)
        print(".", end="", flush=True)
    print(" 🕵️")


def analyze_sentiment(text):
    """Analyzes sentiment of text and classifies it as positive, neutral, or negative."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "positive"
    elif polarity < 0:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return sentiment, polarity


def get_valid_name():
    """Prompts the user for their name, ensuring it contains only alphabetic characters."""
    while True:
        name = input("Agent, what is your name? ").strip()
        if name.isalpha():
            return name
        print(Fore.RED + "Invalid name. Please use only alphabetic characters.")


def print_sentiment_feedback(text, sentiment, polarity):
    """Prints color-coded sentiment feedback with strength and polarity."""
    strength = "strong" if abs(polarity) >= 0.5 else "mild" if abs(polarity) > 0 else "none"

    if sentiment == "positive":
        color = Fore.GREEN
    elif sentiment == "negative":
        color = Fore.RED
    else:
        color = Fore.YELLOW

    print(color + f"Sentiment: {sentiment.upper()} | Strength: {strength} | Polarity: {polarity:.2f}")


def execute_command(command, history, counters):
    """Handles commands like summary, reset, history, and help."""
    command = command.lower()

    if command == "summary":
        print(Fore.CYAN + "\n--- Sentiment Summary ---")
        print(Fore.GREEN + f"Positive: {counters['positive']}")
        print(Fore.RED + f"Negative: {counters['negative']}")
        print(Fore.YELLOW + f"Neutral: {counters['neutral']}")
        print(Fore.CYAN + "-------------------------\n")

    elif command == "reset":
        history.clear()
        counters["positive"] = 0
        counters["negative"] = 0
        counters["neutral"] = 0
        print(Fore.CYAN + "All stored data has been reset.")

    elif command == "history":
        print(Fore.CYAN + "\n--- Conversation History ---")
        if not history:
            print("No messages yet.")
        else:
            for i, entry in enumerate(history, start=1):
                print(f"{i}. \"{entry['text']}\" -> {entry['sentiment']} ({entry['polarity']:.2f})")
        print(Fore.CYAN + "----------------------------\n")

    elif command == "help":
        print(Fore.CYAN + "\n--- Available Commands ---")
        print("summary - Displays the sentiment analysis summary")
        print("reset   - Resets all stored data")
        print("history - Displays all previous messages and their sentiment analyses")
        print("help    - Lists available commands")
        print("exit    - Ends the chat and generates a summary report")
        print(Fore.CYAN + "---------------------------\n")

    else:
        print(Fore.RED + "Unknown command. Type 'help' for a list of commands.")


def generate_final_report(username, history, counters):
    """Generates and saves the final sentiment analysis summary to a file."""
    filename = f"{username}_sentiment_analysis.txt"

    with open(filename, "w") as f:
        f.write(f"Sentiment Analysis Report for {username}\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Total Messages Analyzed: {len(history)}\n")
        f.write(f"Positive: {counters['positive']}\n")
        f.write(f"Negative: {counters['negative']}\n")
        f.write(f"Neutral: {counters['neutral']}\n\n")
        f.write("Detailed History:\n")
        f.write("-" * 40 + "\n")

        for i, entry in enumerate(history, start=1):
            f.write(f"{i}. \"{entry['text']}\"\n")
            f.write(f"   Sentiment: {entry['sentiment']} | Polarity: {entry['polarity']:.2f}\n")

    print(Fore.CYAN + f"\nFinal report saved to {filename}")


def main():
    print(Fore.MAGENTA + "=== Welcome to Sentiment Spy ===")
    username = get_valid_name()
    print(Fore.MAGENTA + f"\nWelcome, Agent {username}! Type a sentence for sentiment analysis.")
    print("Commands: summary, reset, history, help, exit\n")

    history = []
    counters = {"positive": 0, "negative": 0, "neutral": 0}

    while True:
        user_input = input(f"{username}> ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print(Fore.MAGENTA + "\nEnding session and generating report...")
            generate_final_report(username, history, counters)
            print(Fore.MAGENTA + "Goodbye, Agent!")
            break

        elif user_input.lower() in ["summary", "reset", "history", "help"]:
            execute_command(user_input.lower(), history, counters)

        else:
            show_processing_animation()
            sentiment, polarity = analyze_sentiment(user_input)
            print_sentiment_feedback(user_input, sentiment, polarity)

            history.append({
                "text": user_input,
                "sentiment": sentiment,
                "polarity": polarity
            })
            counters[sentiment] += 1


if __name__ == "__main__":
    main()