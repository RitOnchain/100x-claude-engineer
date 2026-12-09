# Lens: frontend

Read for: pages, components, forms, client state, anything a person sees or clicks.

## Every screen has five states
Design and build all of them, not only the happy one:
1. **Loading**: a skeleton or spinner placed where the content will be; no layout jump when data arrives.
2. **Empty**: says what this place is for and offers the first action ("No projects yet. Create one").
3. **Error**: says what happened in plain words and how to recover (retry, go back). Never a raw error object.
4. **Partial / slow**: long lists paginate or virtualize; slow actions show progress.
5. **Success**: the content, plus confirmation after an action (toast or inline message).

## Forms
- Label every field (a visible label, not only a placeholder). Mark optional fields, not required ones, if most are required.
- Validate on blur and on submit, with the same schema as the server where possible. Show the message next to the field.
- Disable the submit button while submitting and prevent double submits. Keep the user's input after an error.
- Use the right input types (`email`, `tel`, `password` with show/hide, `autocomplete` attributes).

## Data fetching
- Use the data library the map lists (TanStack Query, SWR, server components, loaders). Don't hand-roll caching.
- Never fetch in a loop per item; fetch the list.
- Optimistic updates only where a rollback is clear.

## Layout
- Mobile first. Check at 375 px, 768 px and 1280 px wide. No horizontal scroll, tap targets at least 44 px.
- Use the project's existing components, spacing scale and colours. Add a new component only when none fits.

## Performance
- Images sized and lazy-loaded below the fold; modern formats.
- Split code by route; don't ship admin code to every visitor.
- Avoid layout shift: reserve space for images and async content.

## Before calling a UI done
- Run the type check, lint and the component or end-to-end tests the project has.
- Read `${CLAUDE_PLUGIN_ROOT}/engine/unslop.md` and remove anything on its list.
