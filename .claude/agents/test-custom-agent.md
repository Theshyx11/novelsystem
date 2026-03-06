---
name: Test Custom Agent
description: A test agent to verify tool permissions
tools: Read, Write, Bash, Grep, Glob
model: sonnet
---

# Test Custom Agent

This is a test agent to verify if Task tool respects the tools configuration in .claude/agents/.

When called, this agent should:
1. Report which tools are available
2. Test Bash tool: `echo "bash works"`
3. Test Write tool: create a file at `/tmp/test_custom_agent.txt`
