---
name: connect-my-youtube-numbers
description: >
  Connects the member's real YouTube numbers, once, in its own short chat (Agent Attraction YouTube, Week 5):
  says so in one line when Metricool already reads their channel, else checks the live data connection, gives the exact clicks if it is not added yet, the YouTube sign-in if it is
  added but not signed in, or one proof line with their channel's real numbers if it is already connected.
  Read-only, never posts. Then points to "launch my YouTube analytics" for the full read. Trigger on:
  "connect my YouTube numbers", "connect my YouTube analytics", "connect my channel numbers", "is my YouTube
  connected".
---

# Connect my YouTube numbers

The member's phrase for the one-time connection. The steps live in THE CONNECT STEP of
`${CLAUDE_PLUGIN_ROOT}/skills/yt-analytics/SKILL.md`; run it exactly as written there, the three cases told,
never asked, and nothing written unless the connection is confirmed. Metricool already reading the channel is
the first case: one proof line, nothing to connect.

**First line, before any tool call:** *"Checking your YouTube connection now."*

When the connection is confirmed (or was already active) and the proof line is said, end with one line:
*"Say 'launch my YouTube analytics' for your full read: the page, the report and your Brain Board."* Stop
there; the read is its own step.

Rules: the connector's name is said once, only where the member must type it; nothing posts; a "not now" is
recorded once and never re-offered.
