# Playbook: realtime updates (live data, chat, presence)

Lenses: backend, reliability, security, performance.

## Decisions to state
- Transport: polling every few seconds (default for low-frequency updates; simplest and most reliable), Server-Sent Events for one-way server-to-client streams, WebSockets only for true two-way traffic. Use a managed service (the map's, or Pusher/Ably/Supabase Realtime) if hosting persistent connections is hard on the platform.

## Must-haves
- Authenticate the connection and authorize every channel or room subscription on the server.
- Clients reconnect with backoff and resync state after a reconnect (fetch the latest snapshot, then apply events).
- Messages carry an id and a timestamp so clients can drop duplicates and order them.
- The database stays the source of truth; the realtime channel only notifies.
- Rate limit messages per connection. Cap message size.
- Scaling to more than one server needs a shared pub/sub (Redis or the managed service). Say so in the plan.

## Checks to prove
- A change made by one client reaches a second subscribed client.
- A user cannot subscribe to a channel they are not allowed in.
- After a dropped connection, the client catches up without duplicates.
