# simple_chatbot.py

def simple_chatbot(user_query):
    responses = {
        "What was Apple’s revenue in 2023?": "Apple's revenue in 2023 was $383.29 billion.",
        "What was Apple's revenue in 2023?": "Apple's revenue in 2023 was $383.29 billion.",

        "Which company had the highest net income in 2024?": "Microsoft had the highest net income in 2024 with $89.47 billion.",

        "How did Tesla’s revenue change from 2023 to 2024?": "Tesla's revenue increased from $81.46 billion in 2023 to $96.77 billion in 2024.",
        "How did Tesla's revenue change from 2023 to 2024?": "Tesla's revenue increased from $81.46 billion in 2023 to $96.77 billion in 2024.",

        "What is Microsoft’s revenue growth in 2024?": "Microsoft's revenue growth in 2024 was 5.81%.",
        "What is Microsoft's revenue growth in 2024?": "Microsoft's revenue growth in 2024 was 5.81%.",

        "Which company had the lowest net income in 2022?": "Tesla had the lowest net income in 2022 with $12.56 billion."
    }

    return responses.get(user_query, "Sorry, I can only provide information on predefined queries.")


# Simple interactive loop
if __name__ == "__main__":
    print("📊 Welcome to the Financial Chatbot Prototype!")
    print("Type your financial question (or type 'exit' to quit).")
    while True:
        query = input("\nYou: ")
        if query.strip().lower() == 'exit':
            print("Goodbye!")
            break
        response = simple_chatbot(query)
        print("Bot:", response)
