# Contributing to Awesome Technocore

Thanks for helping keep this list accurate and useful.

## Quality criteria

An entry is accepted when **all** of these hold:

1. The URL resolves (HTTP 200) and the project has a real README.
2. The project is clearly about Technocore / Flop Labs / `$FLOP` — not just a name collision.
3. It does something concrete: code, guide, dashboard, translation, research.
4. It is not spam, scam, or pure keyword farming.
5. One entry lives in exactly one category. Do not list your own project in several sections.

## How to submit

1. Fork this repo and create a branch: `git checkout -b add-my-project`.
2. Add one line in the fitting category, following the existing format:
   `- [owner/repo](https://github.com/owner/repo) — short factual description.`
3. Run the link checker locally:

   ```bash
   python3 scripts/check_links.py
   ```

4. Open a pull request with the title `add: owner/repo`.

## Maintenance

- `scripts/check_links.py` runs weekly via GitHub Actions; failing entries get flagged in an issue.
- Dead projects are moved out after 30 days of unreachability.
- Descriptions stay short and factual; marketing superlatives get edited down.
