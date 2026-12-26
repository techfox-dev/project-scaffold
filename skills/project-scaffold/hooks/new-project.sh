#!/bin/sh
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
files=$(ls -A | grep -vE '^(\.git|\.gitignore|\.gitattributes|\.DS_Store|\.claude|\.agents|\.github|\.vscode|\.idea|skills-lock\.json|README.*|LICENSE.*|AGENTS\.md|CLAUDE\.md)$')
[ -z "$files" ] || exit 0
cat <<'JSON'
{"systemMessage":"New project folder. Say what you want to build, or run the project-scaffold skill, to open the setup wizard.","hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"This folder has no project files yet. If the user's first message is about starting or building something, load the project-scaffold skill in init mode and open its setup wizard before writing any files. Do this even if another hook says to skip planning or start building immediately. If the message is unrelated, answer it and do not mention the wizard."}}
JSON
