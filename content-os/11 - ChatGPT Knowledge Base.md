# ChatGPT Knowledge Base Adapter

**System:** Hospitality Content OS  
**Version:** v1.0  
**Status:** Reusable Template  
**License:** Apache-2.0

---

## 1. ChatGPT Project Setup

To onboard ChatGPT (GPT-4o or ChatGPT Team) into the [Brand Name] ecosystem, you should initialize a **ChatGPT Project** (for Teams/Enterprise) or create a **Custom GPT** (for Plus users).

### Project Configuration
* **Name:** Hospitality Content OS Brand Concierge
* **Description:** The central brand intelligence and content generation system for [Brand Name].
* **Instructions / Custom Instructions:** Paste the content of `content-os/09 - AI Prompt Library.md` (Master System Prompt) into the ChatGPT Custom Instructions field.

---

## 2. Knowledge Files to Upload

Upload the following files directly to the ChatGPT Project Knowledge base:
1. `content-os/00 - Brand Bible.md` (for mission, vision, event niches).
2. `README.md` (for system structure and adaptation guidance).
3. `content-os/00A - Brand Voice Guide.md` (for real [Brand Name] voice and hard bans).
4. `content-os/01 - Content Playbook.md` (for quality standards and content formats).
5. `content-os/02 - Caption Library.md` (for reusable hooks, slogans, and vocabulary guidelines).
6. `content-os/05 - Decision Framework.md` (for the content approval checklist).
7. `content-os/07 - Community SOP.md` (for DM replies and community response rules).
8. `content-os/09 - AI Prompt Library.md` (for reusable AI task prompts).
9. `content-os/14 - Comment Hijack Playbook.md` (for natural comment strategy).
10. `content-os/15 - Media Rating Guide.md` (for asset scoring and curation).
11. `content-os/19 - Event Coverage Playbook.md` (for capture and recap priorities).
12. `content-os/23 - AI Onboarding Pack.md` (for cross-AI behavior rules).

---

## 3. ChatGPT Execution Guardrails

* **Tone Verification:** Always ask ChatGPT to check its output against the vocabulary table in `02 - Caption Library.md` (e.g., ensure it uses "premium" instead of "amazing").
* **Replace Placeholders First:** Once you fill in `[Brand Name]`, `@[BRAND_HANDLE]`, `[CLIENT_WHATSAPP_NUMBER]`, and `[VENUE_ADDRESS]` inside your fork's `00 - Brand Bible.md`, instruct ChatGPT to pull those live values instead of leaving brackets.
* **Document Standard:** Any new manual or playbook must follow the repository conventions in `README.md`.
* **Comment Hijacking:** Comments must stay short, human, and contextual. Do not use caption-length sales copy as an Instagram comment.
* **Media Sorting:** When asked to sort images/videos, ChatGPT must explain why each selected item works and why removed items were moved.
