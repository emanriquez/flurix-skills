# UI patterns

Assumes a shadcn/Radix + Tailwind admin (see `backoffice-best-practices`); adapt to the project's kit.

## Entry point

| Option | When |
|--------|------|
| Topbar "Assistant" button → right **Sheet** | Admins who work with the assistant alongside tables |
| Bottom-right **bubble (FAB)** → floating card panel (`rounded-2xl`, not full height) | Occasional use; must not cover table actions |

Avoid full-height drawers that hide the screen the question is about.

## Panel anatomy

1. Header: assistant name, context chip (tenant · screen), close
2. Usage/credits chip (if billed)
3. Starter hints (3–4, specific to the current screen)
4. Messages, with tool chips under assistant replies ("Read members", "Read settings")
5. Pending action card (phase 2+): what will change, **Confirm** (primary) / **Cancel**
6. Composer; typing indicator while waiting

Respect `prefers-reduced-motion`; announce new messages to screen readers (`aria-live="polite"`).

## Suggestion pattern (copilots, drafts)

When AI fills a form, proposes a stage, prioritizes a queue or drafts a message:

- Visible label **Suggestion** (badge) and the source ("based on last 3 interactions")
- Actions: **Accept** · **Edit** · **Discard**
- Accepted suggestions are recorded in the entity timeline as accepted by the person, not by the AI
- Never overwrite user input silently

## Copilot ideas that worked

- Channel message → ticket classification
- Pipeline: suggest next stage + outreach text
- Ticket queue prioritization with an explanation
- Daily brief on the dashboard
- Explain an account's health score
- Collections assist (draft reminder)
- Quote draft from a free-text brief
- Import/convert preview before a bulk action
