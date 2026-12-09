# Lens: accessibility

Read for: any user interface. Accessible UI is also better UI for everyone.

## Must-haves
- Every interactive element is reachable and usable with the keyboard alone, in a logical order, with a visible focus ring.
- Use real elements: `<button>` for actions, `<a href>` for navigation, `<label for>` for inputs. No clickable `<div>`.
- Every image has `alt` text that says what it means (empty `alt=""` for decoration).
- Text contrast at least 4.5:1 (3:1 for large text and UI borders). Don't rely on colour alone to carry meaning (errors also get an icon or text).
- One `<h1>` per page and headings in order. Landmarks: `header`, `nav`, `main`, `footer`.
- Form errors are announced: link the message with `aria-describedby`, and move focus to the first error on submit.
- Dialogs trap focus while open, close on Escape, and return focus to what opened them.
- Respect `prefers-reduced-motion`: no large animations for those users.
- Page language set (`<html lang>`), page title changes per route.

## Quick checks you can run
- An automated pass (axe via Playwright or Testing Library's jest-axe if the project has them) catches roughly a third of issues. Use it, but also tab through the page once.
