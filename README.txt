Financial Chatbot Prototype
---------------------------

This is a simple rule-based Python chatbot that responds to specific financial queries based on revenue and net income data from Apple, Microsoft, and Tesla (2022–2024).

How It Works:
- The chatbot uses a dictionary of predefined questions and responses.
- If the user types a supported query, it returns the financial answer.
- If not, it says it can only handle predefined queries.

Supported Queries:
- What was Apple’s revenue in 2023?
- Which company had the highest net income in 2024?
- How did Tesla’s revenue change from 2023 to 2024?
- What is Microsoft’s revenue growth in 2024?
- Which company had the lowest net income in 2022?

Limitations:
- Only handles **exact** questions from the list above.
- No dynamic data or natural language understanding.
- Not connected to a live database or API.

How to Run:
1. Ensure Python is installed.
2. Run the chatbot using:
   python simple_chatbot.py
