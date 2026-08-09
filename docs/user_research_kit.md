# User Research Kit

## 14-day usage diary

Use `data/sample/usage_diary_template.csv` for a single participant or a consented internal pilot. Record the task, friction, evidence found, workaround, and product hypothesis. Do not record private notes, emails, or identifying details in the repository.

## Interview guide

1. Tell me about the last time you needed to find and reuse evidence for a research task.
2. What did you trust immediately, and what did you verify manually?
3. Where did the workflow slow down or break?
4. What would make a source-linked digest worth returning to?
5. Which output would you save, export, or share, and why?
6. What would make you stop using the product?

Ask permission before recording. Keep a separate consent log outside the public repository. Code each answer into `trust`, `export`, `workflow`, `citation`, `translation`, `price`, or `churn_signal`, then distinguish observation from hypothesis.

Public review exports may omit `user_id`, `theme`, or behavioral fields. `scripts/import_public_reviews.py` assigns an anonymous row key and marks those fields `TODO`; a human must map the raw import before running retention or activation SQL.

## Churn interview prompts

- What changed before you stopped returning?
- Which expected value did not appear?
- Did a source, translation, or workflow failure change your trust?
- What alternative did you use instead?
