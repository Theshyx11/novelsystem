#!/bin/bash

# Check agent version consistency between .claude/agents/ and subagents/

echo "=== Agent Version Consistency Check ==="
echo ""

# Define agent mappings (agent-name -> subagent-path)
declare -A agent_map=(
    ["wittgenstein-dimension-selector"]="meta_analysis_layer/wittgenstein_dimension_selector"
    ["neural-dimension"]="dimension_analysis_layer/neural_dimension_analyzer"
    ["narrative-dimension"]="dimension_analysis_layer/narrative_dimension_analyzer"
    ["style-dimension"]="dimension_analysis_layer/style_dimension_analyzer"
    ["rhythm-dimension"]="dimension_analysis_layer/rhythm_dimension_analyzer"
    ["emotion-dimension"]="dimension_analysis_layer/emotion_dimension_analyzer"
    ["power-dimension"]="dimension_analysis_layer/power_dimension_analyzer"
    ["recognition-dimension"]="dimension_analysis_layer/recognition_dimension_analyzer"
    ["identity-dimension"]="dimension_analysis_layer/identity_dimension_analyzer"
    ["justice-dimension"]="dimension_analysis_layer/justice_dimension_analyzer"
    ["drama-dimension"]="dimension_analysis_layer/drama_dimension_analyzer"
    ["desire-dimension"]="dimension_analysis_layer/desire_dimension_analyzer"
    ["archetype-dimension"]="dimension_analysis_layer/archetype_dimension_analyzer"
    ["ritual-dimension"]="dimension_analysis_layer/ritual_dimension_analyzer"
    ["instinct-dimension"]="dimension_analysis_layer/instinct_dimension_analyzer"
    ["meta-integrator"]="generation_layer/meta_integrator"
    ["chapter-generator"]="generation_layer/chapter_generator"
    ["novel-generator"]="generation_layer/novel_generator"
    ["comparison-agent"]="iteration_layer/comparison_agent"
    ["attribution-agent"]="iteration_layer/attribution_agent"
    ["iteration-agent"]="iteration_layer/iteration_agent"
)

mismatches=0

for agent_name in "${!agent_map[@]}"; do
    agent_file=".claude/agents/${agent_name}.md"
    subagent_dir="subagents/${agent_map[$agent_name]}"

    if [ ! -f "$agent_file" ]; then
        echo "⚠️  $agent_name: Agent file not found"
        continue
    fi

    if [ ! -d "$subagent_dir" ]; then
        echo "⚠️  $agent_name: Subagent directory not found"
        continue
    fi

    # Extract version from agent file (look for version: v{n})
    agent_version=$(grep -oP '(?<=version: v)\d+(\.\d+)?' "$agent_file" | head -1)

    # Find latest version in subagent directory
    latest_version=$(ls "$subagent_dir"/v*.md 2>/dev/null | grep -oP 'v\K\d+(\.\d+)?' | sort -V | tail -1)

    if [ -z "$agent_version" ]; then
        echo "❌ $agent_name: No version found in agent file"
        ((mismatches++))
    elif [ -z "$latest_version" ]; then
        echo "⚠️  $agent_name: No versions found in subagent directory"
    elif [ "$agent_version" != "$latest_version" ]; then
        echo "❌ $agent_name: v$agent_version (agent) != v$latest_version (latest subagent)"
        ((mismatches++))
    else
        echo "✅ $agent_name: v$agent_version (synced)"
    fi
done

echo ""
echo "=== Summary ==="
echo "Total mismatches: $mismatches"

if [ $mismatches -gt 0 ]; then
    exit 1
else
    exit 0
fi
