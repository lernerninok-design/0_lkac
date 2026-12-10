# Design-system ownership

Figma is the design source. The main agent works with the user to verify
and update the local cache or add a missing Figma variant when approved.
Report the gap, use existing conventions and verified tokens, obtain
approval for the Figma edit and sync the affected local files and indexes.
After saving cache changes, run `python3 design-system/scripts/check_cache.py`
from the project root; after saving inline DS tokens without a cache change,
pass `--page <product-html>` for the actual page. Resolve flagged differences
before claiming sync. This check uses only files, never starts a reviewer
and never verifies live Figma. For a live check, inspect only the Figma
nodes and modes affected by the task; keep existing unresolved links in
the one audit queue.
Use the relevant DS skills for the work, not a separate automatically
launched designer. The user can separately start `design_system_designer`
after the work for a read-only audit of the library and cache. Its queue is
evidence, not a trigger. It reports discrepancies; the main agent and user
handle any corrections.
