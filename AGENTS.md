# OfficeCLI Rules for Pi
- For .xlsx files, always use the bash tool with this exact sequence:
  1. officecli create <path.xlsx>
  2. officecli add <path.xlsx> /Sheet1 --type csv --prop data="<csv>" --prop hasHeader=true --prop startCell=A1
  3. officecli validate <path.xlsx>
- Never use the write tool to create or overwrite .xlsx files.
- Keep CSV data compact and single-sheet unless explicitly asked otherwise.

# Google Workspace (gwscli) Rules for Pi
- Default to read-only commands (listing files, reading calendar/messages) unless the user explicitly asks to create, send, modify, or delete data.
- If a gwscli command fails due to a disabled API or missing scope, report the exact error instead of retrying blindly.

# Memory Rules for Pi
- Read MEMORY.md once at the start of a task when preferences, paths, or prior decisions might apply.
- When the user says to remember something or confirms a working command/workflow, append a short bullet to MEMORY.md using the edit tool.
- Do not dump raw command logs, full JSON outputs, or unverified guesses into MEMORY.md.
