# Gemini Knowledge Base Adapter

**System:** Hospitality Content OS  
**Version:** v1.0  
**Status:** Reusable Template  
**License:** Apache-2.0

---

## 1. Adapter Overview

This document outlines how the **Gemini CLI / Gems** workflow uses the Hospitality Content OS Brand Operating System to maintain total consistency in the workspace.

## 2. Gemini Grounding Protocol

Whenever Gemini starts a new session or processes a user request:
1. It **MUST** read `content-os/00 - Brand Bible.md`, `content-os/00A - Brand Voice Guide.md`, `content-os/05 - Decision Framework.md`, `content-os/23 - AI Onboarding Pack.md`, and `README.md` to load the active brand voice, folder conventions, and decision rules.
2. It **MUST NOT** write hardcoded API keys or credentials directly to files; it must use the approved local credential store or local `.env` files without copying secrets into Hospitality Content OS docs.
3. For product work or content workflows, it maps the task to the **Content Decision Framework** to determine the objective, platform, format, and CTA.
4. For comment hijacking, it **MUST** use `content-os/14 - Comment Hijack Playbook.md`.
5. For media sorting, it **MUST** use `content-os/15 - Media Rating Guide.md`.
6. For event capture or recap strategy, it **MUST** use `content-os/19 - Event Coverage Playbook.md`.

---

## 3. Directory Mapping for Gemini

To prevent files from being scattered, Gemini must strictly follow this file routing map:

| Action | Path to Use |
| :--- | :--- |
| **Pasting raw chats/ideas** | Append to `10_Notes/context_intake.md` in your active weekly pack. |
| **Updating active tasks** | Update your team task board. |
| **Writing copy** | Save in the current week's folder, e.g., `Weeks/YYYY-MM-DD_to_YYYY-MM-DD_Content_Pack/06_Copy_Bank/captions.md`. |
| **Creating Hospitality Content OS docs** | Follow `README.md` first. |
| **Comment strategy** | Use `content-os/14 - Comment Hijack Playbook.md`. |
| **Media sorting** | Use `content-os/15 - Media Rating Guide.md`. |
