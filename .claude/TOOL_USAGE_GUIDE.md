## TOOL USAGE GUIDELINES - CRITICAL

### For Creating Long Files (>1000 lines)

**MUST use Bash heredoc for one-time write**. DO NOT use Edit to append:

```bash
cat > workspace/dimension_analysis/{work_id}/neural_dimension_v{n}_{date}.md << 'EOF'
[Complete content here]
EOF
```

**FORBIDDEN approaches**:
- Writing part first, then using Edit to append (Edit requires old_string parameter, error-prone)
- Multiple Write calls (will overwrite previous content)

**If content exceeds token limit**, split into 2-3 parts and append with >>:

```bash
# Part 1
cat > file.md << 'EOF'
[First half]
EOF

# Part 2
cat >> file.md << 'EOF'
[Second half]
EOF
```

### Edit Tool Usage Rules

Edit tool requires THREE mandatory parameters:
- file_path: File path
- old_string: Original text to replace (must match exactly)
- new_string: New text

**ONLY use Edit when**:
- Modifying specific part of existing file
- old_string can be precisely located (<100 lines)

**DO NOT use Edit when**:
- Creating new files
- Appending large content
- old_string is uncertain or too long
