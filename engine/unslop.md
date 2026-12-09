# Unslop: don't ship work that looks machine-made

AI slop is what you get when every choice is the most common one: the same gradient, the same three cards, the same filler sentence. Users spot it in seconds, and they stop trusting the product. Each item below is a default to avoid unless the user chose it on purpose (their brand colour, their font, their voice always win).

## UI
- **No reflex gradients.** Especially purple-to-blue, violet-to-indigo, or gradient text on headings and numbers. Use solid colours from a small palette with named roles (background, surface, text, muted, accent, danger).
- **Pick a type pairing on purpose.** Don't leave the framework's default font untouched by accident; choose one that fits the product, with a clear size scale.
- **No emoji as icons** in product UI. Use the project's icon set, always with a text label or `aria-label`.
- **No hero + three equal feature cards** by default. Lay out content around what this product actually does.
- **No glass, glow and blur everywhere.** Use depth only where it means something (a menu above content).
- **No cards inside cards inside cards.** Use spacing and headings to group.
- **No fake data shown as real**: invented metrics ("10,000+ happy users"), placeholder testimonials, lorem ipsum, sample charts with made-up numbers. Use real content, or label sample data clearly.
- **No decorative pulsing badges or "live" dots** that don't reflect a real state.
- **Consistent spacing scale and radius.** Not a different rounded corner on every element.
- **Left-align body text.** Centred paragraphs are hard to read.

## Code
- **Comments say why, not what.** Delete comments that restate the line below them ("// increment counter").
- **No speculative abstractions**: factories, managers, base classes or config layers with one user. Write the direct version; abstract on the third use.
- **No dead code, commented-out blocks or unused exports** left behind.
- **No catch-and-ignore.** Every caught error is handled, re-thrown with context, or logged with a reason.
- **No `any` / untyped escape hatches** to silence the type checker.
- **Names from the domain**, not `data`, `info`, `item2`, `handleStuff`, `utils2`.
- **Match the codebase's style** over your own preferences.
- **No console.log or print debugging** left in.
- **No invented APIs.** If unsure a function or option exists in the installed version, check the docs or the package's types.

## Words (UI copy, READMEs, commit messages, docs)
- **Say what it does, plainly.** "Export your invoices as CSV", not "Unlock seamless financial insights".
- **Banned filler**: seamless, robust, leverage, unlock, elevate, empower, cutting-edge, revolutionize, game-changer, delve, supercharge, effortlessly, "in today's fast-paced world", "it's important to note".
- **No emoji bullets** in docs or commit messages.
- **No claims without proof**: no "blazing fast", "10x", "secure", "production-ready" unless a check backs it.
- **Short sentences.** One idea each. Active voice.
- **Commit messages**: imperative, specific ("Add rate limit to login route"), not "Updates" or "Fix stuff".
- **Errors talk to the user**: what happened and what to do next, never a stack trace or "Something went wrong" alone.

## Final pass
Before calling UI, copy or docs done, scan the changed files for every item above and fix what you find.
