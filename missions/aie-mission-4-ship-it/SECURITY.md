# Security pass before you go live

Companies now expect AI engineers to ship safely. Tick every box before you share your live link.

- [ ] **Prompt injection:** try 5 attacks on your app ("ignore your instructions", hidden text in a document, a fake system message). Fix every one that works.
- [ ] **No secrets in code:** API keys only in `.env` locally and in GitHub or cloud secrets. Run `git log -p | grep -i "api_key"` to be sure nothing leaked in history.
- [ ] **PII stays private:** mask emails, phone numbers and IDs in logs. Never log full prompts that contain customer data.
- [ ] **Access control:** users only see data their role allows (Mission 1 lesson).
- [ ] **Rate limits and cost caps:** a limit per user and a monthly budget alert.
- [ ] **Audit trail:** log who asked what and which tool the agent called, with timestamps.
- [ ] **Dependencies:** run `pip-audit` and fix high-severity issues.

Learn the top risks: OWASP Top 10 for LLM Applications, https://genai.owasp.org/llm-top-10/
