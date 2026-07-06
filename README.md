# Dakota's AI Agent Project

Thanks for checking out this AI Agent project I've been working on!

This project follows the Boot.dev [Build an AI Agent in Python](https://www.boot.dev/courses/build-ai-agent-python) course.

While some of the code is provided by Boot.dev course writer, such as the calculator program used for testing and some example code, most of the code was written by myself as I worked my way through the instructions. I did my best to comment which pieces of code were provided in the instructions.

> [!WARNING]
> Be aware that while this agent functions and some safeguards have been put in place, it should be used with caution, as it does not have all safeguards like other agent programs out there. It is not intended for production use, but as a learning opportunity project.
>
> The agent **CAN**:
> - Read the names and metadata about the directories and files in its working directory
> - Read the contents of the files in the working directory
> - Create, write to, or overwrite files in the working directory
> - Execute arbitrary python files within its working directory
>
> Implemented safeguards include: 
> - All agent tools have guardrails limiting the agent to a specific working directory (and any of its sub-directories), specified by the user as a required command line argument.
> - Agent is limited by default to 20 loop cycles to limit the agent from eating up API calls. (However, this value can be changed with an optional command line argument.)

## What can this agent do?
This agent curently uses the Gemini 2.5 Flash Model by Google. It can, within the bounds of a user specified working directory, list, read, and write to any file, and can execute python files as requested by the model.

The agent will attempt to make a tool call plan and execute it if the agent is asked to perform specific actions such as, but not limited to, writing files or being asked to fix a program bug.

However, if the agent determines that tools are not needed to complete the users request, it will act as a simple AI Chatbot. Effectively, you are not limited to only development/coding with this agent, but rather, the full Gemini 2.5 Flash model with some extra tools built in.

The agent **does not currently** store information between program sessions, ie. it has no ability to remember previous conversations if the program is restarted.

There is an included calculator program ('/calculator') that can be used to test the agents functionality. Feel free to break the calculator program and have the agent try to fix it!

>[!CAUTION]
>Remember to set the agents working directory when launching the program. The /calculator directory is a great place to limit the agent to!

## Setup
This agent requires a Google Gemini API key to function. The program will auto-generate a '.env' file on the first run and places the file in the same directory as the main.py file. This file will need to be updated before the program makes any calls to the Gemini model.

## Usage and Help
When launching the agent program, there are several required arguments such as a prompt (what you want to ask the model, or what task it should perform), and a working directory that the agent will be limited to. Currently, 

To see a list of all command line arguments and additional help text, run:

    python3 main.py --help

## Future Features
The following is a list of planned features:

- Ability to pass a prompt file as an argument in addition to ad-hoc command line arguments.
- Ability to select different models
- Interactive mode to allow conversing with agent instead of processing a single task and exiting.