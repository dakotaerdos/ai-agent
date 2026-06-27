import argparse

parser = argparse.ArgumentParser(description="Gemini AI Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt to be provided to AI Model")
parser.add_argument("working_directory", type=str, help="Path to directory the agent should be limited to. Agent will have access to directory and any sub-directories within it.")
parser.add_argument("-l", "--limit", type=int, default=20, help="Max number of loop cycles to limit the agent to. The default is 20 cycles.")
parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
