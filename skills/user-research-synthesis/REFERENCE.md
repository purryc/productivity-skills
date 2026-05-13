# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~project tracker` might mean Linear, Asana, Jira, or any other tracker with an MCP server.

Plugins are **tool-agnostic**: they describe workflows in terms of categories such as project tracker, design, product analytics, and user feedback rather than specific products. The original Propane plugin `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this skill

| Category | Placeholder | Included servers | Other options |
|---|---|---|---|
| Chat | `~~chat` | Slack | Microsoft Teams |
| Project tracker | `~~project tracker` | Linear, Asana, monday.com, ClickUp, Atlassian Jira/Confluence | Shortcut, Basecamp |
| Knowledge base | `~~knowledge base` | Notion | Confluence, Guru, Coda |
| Design | `~~design` | Figma | Sketch, Adobe XD |
| Product analytics | `~~product analytics` | Amplitude, Pendo | Mixpanel, Heap, FullStory |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny, UserVoice |
| Meeting transcription | `~~meeting transcription` | Fireflies | Gong, Dovetail, Otter.ai |

## Inputs for planning and reporting

| Input category | Placeholder(s) | What to pull |
|---|---|---|
| Communications | `~~chat` | Team discussions, decisions, blockers, stakeholder threads |
| Data | `~~product analytics` | Usage, funnels, cohorts, adoption, metrics |
| Research | `~~knowledge base`, `~~user feedback`, `~~meeting transcription` | Prior research, specs, tickets or feedback, meeting notes |
| Teams / work | `~~project tracker` | Tickets, status, assignees, milestones, capacity |

## Context

The original Propane plugin can load `context/role.md` and `context/company.md`. This standalone Codex skill install does not include those plugin-level context files by default, so use the user's current workspace instructions and any explicitly provided project or company context instead.
