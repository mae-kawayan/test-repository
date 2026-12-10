---
description: 調べ物の担当
tools: Read, Bash, Grep
hooks:
  PreToolUse:
    - matcher: Bash
      hooks:
        - type: command
          command: echo check
mcpServers:
  github:
    command: x
permissionMode: acceptEdits
memory: project
color: blue
---
頼まれたことを調べて、分かったことを短くまとめてください。
