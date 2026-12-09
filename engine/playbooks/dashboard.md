# Playbook: dashboards and admin screens

Lenses: product, frontend, performance, data, security, accessibility.

## Start from questions, not widgets
- Write down the 3 to 5 questions the dashboard answers ("How many signups this week vs last?", "Which orders are stuck?"). Every chart or table answers one of them; anything that answers none is cut.
- Put the most important number top-left. Show a comparison (vs last period) next to every headline number.

## Decisions to state
- Data source and freshness (live query, cached for N minutes, or a nightly rollup). Default: cached aggregates for anything over ~100k rows.
- Time zone used for "today" and "this week" (the user's, stated on screen).
- Who can see it (admin role check on the server, not just a hidden link).

## Must-haves
- Aggregations done in the database, not by loading every row into the app.
- Every chart has a title that states what it shows, labelled axes with units, and an empty state.
- Tables: sortable on key columns, paginated, filter state kept in the URL, CSV export only if asked.
- Real data or clearly labelled sample data. Never invented numbers presented as real.
- Loading skeletons in the shape of the final layout. Works at 1280 px and stays usable at 375 px.
- Read `${CLAUDE_PLUGIN_ROOT}/engine/unslop.md`: dashboards are where generic AI design shows most.

## Checks to prove
- Each headline number matches a direct query against the database for the same period.
- A non-admin user gets 403/404 on the dashboard route and its data endpoints.
- The page loads within budget with a realistic amount of data (seed enough rows to test it).
