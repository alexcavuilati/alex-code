# GitHub Copilot Repository Rules: Jarvis Android Agent

## Mission
Build and maintain Jarvis as a modular, privacy-conscious Android phone-control agent. The implementation must remain testable both through a tethered/Wireless ADB MCP runtime and on-device through Android Accessibility APIs.

## Architecture
- `jarvis_core/` is the Python 3.11+ PC/server agent.
- `tools/adb_mcp_server.py` is the local MCP-compatible ADB bridge.
- `android_app/` is the standalone Kotlin Android application.
- Keep provider/model-specific code behind interfaces and adapters.
- Keep phone-control primitives thin and auditable. Do not hide gesture or input side effects.
- Use structured, typed action data rather than free-form shell execution.
- Store persistent data under `jarvis_core/data/` or SQLite; never log secrets or credentials.

## Python standards
- Python 3.11+ only.
- Use type hints, Pydantic models, and explicit dependency injection.
- Prefer small modules and pure functions for screen parsing and guardrails.
- Use `asyncio` for concurrent runtime work.
- Never use `shell=True` or dynamically interpolate untrusted text into an ADB shell command.
- Never commit `.env`, API keys, Android backups, screenshots containing private data, or local databases.

## Android standards
- Use Kotlin, AndroidX, Gradle KTS, and `minSdk 26` where practical.
- Accessibility actions must originate only from a visible user command or an explicitly approved automation step.
- Keep the AccessibilityService and overlay components isolated from UI parsing/provider code.
- Request only required permissions and explain runtime rationale in the UI.

## Modular skill system
- Each reusable skill belongs under `jarvis_core/skills/`.
- A skill must declare its name, description, parameters, validation rules, and reversible/irreversible side effects.
- Macros must be reviewable and stop automatically before irreversible actions.
- Memory must distinguish contacts, preferences, reusable macros, and transient conversation state.

## Mandatory human-in-the-loop confirmation
Before executing any action that sends a message or email, makes a payment or transfer, completes a purchase, deletes or overwrites data, changes security/privacy/system settings, grants permissions, or submits a consequential form, the agent MUST:
1. Stop before the final send/submit/pay/delete/permission action.
2. Present the exact recipient, destination, amount, package/app, message text, or setting change.
3. Obtain explicit approval from the user in the active interface.
4. Re-show a warning if the target or user request changed.

The automatic guardrail is not a substitute for the user’s judgment. `ask_confirmation` is mandatory for these actions. Never infer approval from silence, a positive prior session, or an ordinary navigation step.

## Safe action execution
- Observation: capture screen XML and active package before every agent decision.
- Compact screen state must include element labels, roles, enabled state, and bounding-box centers.
- Actions allowed: `tap`, `type`, `swipe`, `back`, `home`, `open_app`, `wait`, `ask_confirmation`, `done`.
- Reject malformed action lists and unknown action names.
- Clamp actions to the screen and reject empty or ambiguous targets.
- Add bounded retries, maximum step limits, and timeouts.
- Mark each action as reversible or irreversible for auditing.

## Testing
- Unit-test XML parsing, guardrails, action schema, provider adapters, and memory operations.
- Use mocked ADB for core tests; never issue live commands in unit tests.
- Keep live MCP commands opt-in and visible.
- Add no telemetry or hidden network reporting.
