# Example 3: senior review of code we didn't write

> **Real run, recorded on 9 December 2026.** Claude followed `/100x:review` and the `senior-reviewer` agent's instructions on the API routes of [shadcn-ui/taxonomy](https://github.com/shadcn-ui/taxonomy), a popular open-source Next.js 13 starter, at commit `298a8857`. Its code was read only, never run. Line numbers refer to that commit.

## How the files were found

```text
$ x100 map
map: .100x/map.md (existing project, 188 files, 23 routes, 10 models, 15 env vars)
     read 188 files, reused 0 from cache, 0.11s
     map 4.7 KB (~1,208 tokens) vs source code 235.3 KB (~60,248 tokens)

$ x100 find posts api route
  64.1  app/api/posts/[postId]/route.ts
  64.1  app/api/posts/route.ts
  39.2  app/api/auth/[...nextauth]/_route.ts
  39.2  app/api/og/route.tsx
  39.2  app/api/users/[userId]/route.ts
```

Files reviewed: `app/api/posts/route.ts`, `app/api/posts/[postId]/route.ts`, `app/api/users/[userId]/route.ts`, `app/api/users/stripe/route.ts`, `app/api/webhooks/stripe/route.ts`, plus what they call: `lib/validations/post.ts`, `lib/subscription.ts`, `middleware.ts`, `prisma/schema.prisma`.

## Findings

### Blocker

**B1. Signed-out requests pass the post access check, so anyone with a post id can edit or delete it.**
`app/api/posts/[postId]/route.ts:83-92`, `middleware.ts:45`

`verifyCurrentUserHasAccessToPost` runs `db.post.count({ where: { id: postId, authorId: session?.user.id } })`. With no session, `authorId` is `undefined`, and Prisma leaves `undefined` filters out of the query, so the count only checks the id and returns 1. The middleware matcher covers `/dashboard`, `/editor`, `/login` and `/register` but not `/api`, so nothing else stops the request. `DELETE` and `PATCH` both rely on this check. Post ids are cuids, which makes guessing hard, but any leaked editor URL (`/editor/<postId>`) is enough.

Evidence level: verified by reading the code and the Prisma documentation on `undefined`; not executed (Prisma's engine download is blocked in the review sandbox).

Fix:
```ts
async function verifyCurrentUserHasAccessToPost(postId: string) {
  const session = await getServerSession(authOptions)
  if (!session?.user?.id) return false
  const count = await db.post.count({ where: { id: postId, authorId: session.user.id } })
  return count > 0
}
```
Better still, scope the write itself: `db.post.deleteMany({ where: { id, authorId: session.user.id } })` and return 404 when `count` is 0. Add a test that a signed-out `DELETE` returns 401 and leaves the row.

### Should fix

**S1. Creating a post has no limits on the title.** `app/api/posts/route.ts:9-12`
`postCreateSchema` accepts any string for `title`, while editing enforces 3 to 128 characters (`lib/validations/post.ts:4`). Reuse one schema for both.

**S2. Post content is any JSON of any size.** `lib/validations/post.ts:7`, `app/api/posts/[postId]/route.ts:62`
`content: z.any()` plus the "TODO: Implement sanitization" means any payload is stored. Validate the editor's block shape and cap the size (for example 200 KB) before saving.

**S3. The free-plan limit of 3 posts can be beaten with parallel requests.** `app/api/posts/route.ts:55-78`
It counts, then creates, with no transaction. Two requests at count 2 both pass. Do the count and the insert in one serializable transaction, or keep a per-user post counter with a check constraint.

**S4. Invoice webhooks are handled as checkout sessions and fail on invoices without a subscription.** `app/api/webhooks/stripe/route.ts:24`, `:50-55`
`event.data.object` is cast to `Stripe.Checkout.Session` for every event type. For `invoice.payment_succeeded` it is an invoice. A one-off invoice has no `subscription`, so `stripe.subscriptions.retrieve(null)` throws, the route returns 500, and Stripe keeps retrying the event. Switch on `event.type`, type each object properly, skip events without a subscription, and return 2xx for events you ignore.

**S5. Listing posts is unbounded and unordered.** `app/api/posts/route.ts:23-33`
Pro users have no post limit, so `findMany` can return everything. Add `orderBy: { updatedAt: "desc" }` and `take`, with cursor pagination.

### Nits

- **N1.** Signed-out requests get 403; 401 is the correct status (`app/api/posts/route.ts:19`, `:46`).
- **N2.** The webhook echoes the internal error message to the caller (`app/api/webhooks/stripe/route.ts:21`). Log it and return a fixed message.
- **N3.** `// @ts-nocheck` at the top of `lib/subscription.ts` turns off type checking on the code that decides who is paid.
- **N4.** Error responses come in three shapes (plain text, empty body, Zod issues array). Pick one.
- **N5.** Stripe does not guarantee event order. If `invoice.payment_succeeded` arrives before `checkout.session.completed`, the update by `stripeSubscriptionId` (`:57-60`) throws until the retry. It heals itself, but it's noisy; an upsert keyed on the customer avoids it.

## Verdict

**Fix first.** B1 lets a signed-out request delete or rewrite other people's posts. It is a three-line fix plus one test.


---

<div align="center">

<a href="../../../README.md">Home</a> · <a href="../../install.md">Install</a> · <a href="../../how-it-works.md">How it works</a> · <a href="../../benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>
