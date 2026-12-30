# Contributing

Contributions to Hospitality Content OS are welcome via pull requests.

## Before you submit

1. Keep templates reusable across hospitality, dining, and nightlife teams.
2. Use generic placeholders (`[Brand Name]`, `@[BRAND_HANDLE]`, `[CLIENT_WHATSAPP_NUMBER]`, `[VENUE_ADDRESS]`) instead of real venue contacts, client names, or personal handles.
3. Never commit raw guest media, login notes, private chats, API keys, or local filesystem paths.
4. Keep prose plain and direct.

## Branches and checks

Use `feat/<scope>`, `fix/<scope>`, `docs/<scope>`, or `chore/<scope>` branches. Stage only intended changes, then run these commands from the repository root:

```sh
python -m pip install -r requirements.txt
python -m scripts.check_repository
python -m unittest discover -s tests -v
git diff --cached --check
```

The repository checks examine tracked files, validate all example packs, and flag common credential and contact patterns, legacy terms and broken inline relative Markdown links. Use only independently invented examples with reserved `.example` booking hosts. Review every changed file for private details the automated checks cannot recognize.
