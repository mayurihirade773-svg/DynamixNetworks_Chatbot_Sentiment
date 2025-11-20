# app.py

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from datetime import datetime

# Sentiment analyzer object
analyzer = SentimentIntensityAnalyzer()

# Conversation history for context awareness
conversation_history = []  # list of dicts: {user, bot, sentiment, time}


def analyze_sentiment(text):
    """
    Use VADER to get sentiment label and score
    """
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        label = "positive"
    elif compound <= -0.05:
        label = "negative"
    else:
        label = "neutral"

    return label, compound


def generate_response(user_message, sentiment_label, sentiment_score):
    """
    Very simple rule-based response generation
    Uses:
    - user_message
    - sentiment_label (positive/negative/neutral)
    - previous context from conversation_history
    """

    # Simple intent detection
    msg_lower = user_message.lower()

    # Greeting intent
    if any(word in msg_lower for word in ["hello", "hi", "hey", "namaste"]):
        return "Hi! I'm the Dynamix AI chatbot. How are you feeling today?"

    # Asking about the bot
    if "who are you" in msg_lower or "what can you do" in msg_lower:
        return (
            "I'm an AI-powered chatbot with sentiment analysis. "
            "I can chat with you and try to understand whether you sound positive, "
            "negative, or neutral, and respond accordingly."
        )

    # Check previous context (last user message)
    previous_user = None
    if conversation_history:
        previous_user = conversation_history[-1]["user"]

    # Sentiment-based response
    if sentiment_label == "negative":
        base_response = (
            "I sense you're not feeling great. "
            "Do you want to tell me more? I'm here to listen."
        )
    elif sentiment_label == "positive":
        base_response = (
            "You sound quite positive! That's nice to hear. "
            "What else is going well for you?"
        )
    else:  # neutral
        base_response = (
            "Got it. Thanks for sharing. "
            "Tell me more or ask me anything you like."
        )

    # Add a small bit of context-awareness
    if previous_user:
        context_part = f" Earlier you said: \"{previous_user}\""
    else:
        context_part = ""

    return base_response + context_part


def log_interaction(user_message, bot_message, sentiment_label, sentiment_score):
    """
    Log each turn in a simple text file for 'dashboard/logging'
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save in memory
    conversation_history.append(
        {
            "time": now,
            "user": user_message,
            "bot": bot_message,
            "sentiment": sentiment_label,
            "score": sentiment_score,
        }
    )

    # Append to a log file (you can open this file later as 'dashboard')
    with open("chat_logs.csv", "a", encoding="utf-8") as f:
        # time,user_message,bot_message,sentiment,score
        line = f'"{now}","{user_message}","{bot_message}","{sentiment_label}",{sentiment_score}\n'
        f.write(line)


def main():
    print("=== Dynamix Networks: AI-Powered Chatbot with Sentiment Analysis ===")
    print("Type 'exit' to quit.\n")

    while True:
        user_message = input("You: ")

        if user_message.lower() in ["exit", "quit", "bye"]:
            print("Bot: Thank you for chatting with me. Goodbye! 👋")
            break

        # 1) Sentiment analysis
        sentiment_label, sentiment_score = analyze_sentiment(user_message)

        # 2) Response generation with context
        bot_message = generate_response(user_message, sentiment_label, sentiment_score)

        # 3) Logging / dashboard
        log_interaction(user_message, bot_message, sentiment_label, sentiment_score)

        # 4) Print response with sentiment info
        print(f"Bot ({sentiment_label} | score={sentiment_score:.3f}): {bot_message}\n")


if __name__ == "__main__":
    main()
