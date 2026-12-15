---
name: launch-my-youtube-analytics
description: >
  The member's full YouTube analytics in one phrase (Agent Attraction YouTube, Week 5): the deep dive on their
  channel, measured in agent conversations, not views; read from Metricool, their live data connection, or
  both, their Studio screenshots, or the public channel; then three things every time: the full report saved in their Content
  folder, an analytics page drawn in the chat (their numbers as pictures, which videos brought agents,
  coaching points, video ideas, and what Mike would tell them, from his own playbook), and their Brain Board
  updated. Read-only: nothing posts. Trigger on: "launch my YouTube analytics", "my YouTube analytics",
  "show me my YouTube numbers", "tell me my YouTube data", "how is my channel doing for agents".
---

# Launch my YouTube analytics

The member's phrase for the full read. This skill is the door; the work is the deep dive in
`${CLAUDE_PLUGIN_ROOT}/skills/yt-analytics/SKILL.md`, run exactly as written there.

**First line, before any tool call:** *"Reading your YouTube numbers now. In a few minutes you'll have the read
here, a page with your numbers and Mike's coaching, the full report in your Content folder, and your Brain
Board updated."* Then work; never narrate tool calls, file names or skill names.

1. **Run THE DEEP DIVE** from `${CLAUDE_PLUGIN_ROOT}/skills/yt-analytics/SKILL.md`, in this session, from its
   Step 0 (live numbers only when they are already there: Metricool first when the channel is connected there, the
   live data connection for what Metricool does not give, never the same number twice), through the dive, the Save + seed steps, the
   analytics page, and the closing line. Never a competition point, never another channel.
2. **No live numbers yet** (neither Metricool nor the live connection reads the channel) → the dive runs on what the Brain holds and the public channel, says so once, and
   ends with: *"For your real view counts, say 'connect my YouTube numbers'."*
3. **A scoped question** ("how did my last video do") → that skill's video read, not the dive.

Rules: plain words, told not asked; nothing posts; every number real and sourced; the member's own typical
video is the benchmark.
