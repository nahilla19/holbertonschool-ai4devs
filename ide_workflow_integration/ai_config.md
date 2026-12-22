# AI Assistant Configuration

## IDE Setup

- IDE: Visual Studio Code.
- AI assistant: OpenAI Codex extension.
- Workspace: `holbertonschool-ai4devs`.
- Project directory: `ide_workflow_integration`.
- Project configuration: `.copilot-settings.yaml` in the project directory. It records the language rules and review workflow. When using Codex, include the relevant rules in the prompt.

## Language-Specific Rules

### Python

- Use Black formatting.
- Add type hints to function parameters and return values.
- Follow any stricter formatting rules stated in the assignment.

### JavaScript

- Follow the Airbnb JavaScript style guide for this configuration.
- Use semicolons and prefer `const` unless a variable is reassigned.
- Follow the assignment's required linter if it specifies a different style.

## Specialized AI Workflow: Code Review

1. Open the file in VS Code and select the code you want reviewed.
2. Open Codex chat and provide the code and the relevant language rules.
3. Ask Codex to review correctness, security, performance, and missing tests without editing any files.
4. Check the suggestions, apply the useful fixes yourself, and run the local tests before committing.

### Reusable Review Prompt

> Review the selected code using the project rules for its language. Flag correctness issues, security concerns, performance problems, and missing tests. For each finding, give the file and line if available, explain the impact, and suggest a fix. Do not edit files or run commands.

## Setup Check

I asked Codex what `len([1, 2, 3])` returns. It replied `3`, confirming that Codex chat responds in VS Code.