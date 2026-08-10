---
name: ssr-hydration-debugging
description: Debug bugs that only appear in a production SSR build - mismatched ids, broken aria-controls / label-for pairs, hydration warnings, "works in dev, breaks in prod". Use when a defect vanishes under `nuxt dev` / `next dev`, when axe reports aria-valid-attr-value or missing labels only in CI, or when server and client HTML disagree.
---

# SSR hydration debugging

The whole class: it works in dev, it fails in a production build, and the
symptom is an attribute pointing at an element that does not exist.

## Rule zero

**Dev servers do not reproduce these.** Never conclude "fixed" from `nuxt dev`.
Build for production and run the real server, every time:

```bash
nuxt build && node .output/server/index.mjs
```

## The `useId` divergence

The most common cause. Frameworks generate ids from a counter that walks the
component tree. Vue forks that namespace at every async boundary, so a page with
a top-level `await` in `<script setup>` can consume a different number of ids on
the server than on the client.

What that produces:

- Server renders `component-v-0-0-16-0-*`, client computes `component-v-0-0-2-0-*`
- Hydration keeps the **server's** DOM, so `id` and any attribute rendered during
  SSR stay correct
- Any attribute computed **fresh on the client** picks up the client's value and
  now points at nothing

That asymmetry is the tell. `id` and `aria-labelledby` look right; `aria-controls`
or `for` is wrong. It is not random, and it is not a double mount.

Known shapes: `aria-controls` on tab triggers, `label[for]` against a control's
`id`, `aria-describedby` on form fields, anything a component only wires up in
`onMounted`.

## Diagnosis, in order

**1. Compare server against client directly.** Do not infer, print both.

```js
// raw SSR html, before any JS runs
const html = await (await request.get('/page')).text()
const ssrIds = [...html.matchAll(/id="(prefix-[^"]*)"/g)].map(m => m[1])

// after hydration
await page.goto('/page'); await page.waitForLoadState('networkidle')
const domIds = await page.evaluate(() => [...document.querySelectorAll('[role="tabpanel"]')].map(e => e.id))
```

**2. Check the invariant, not the value.** The question is never "is this id
pretty", it is "does the thing it references exist":

```js
await page.evaluate(() => [...document.querySelectorAll('[aria-controls]')]
  .filter(el => !document.getElementById(el.getAttribute('aria-controls'))).length)
```

**3. Count instantiations before blaming double mounting.** Instrument the
component's id generation to push into a global array, then read it in the
browser. One entry with the wrong value means divergence. Two entries mean a
genuine double mount. These need opposite fixes, so measure rather than assume.

**4. Production strips hydration warnings.** An empty console proves nothing.
Compare the HTML.

## Fixing

The durable fix is **one side of the pair records the real rendered value, and
the other side reads it back** — instead of both sides recomputing from a shared
seed that can drift.

Prefer that over:

- Rewriting attributes in `onMounted` from app code (patches the symptom, has to
  be repeated at every call site)
- Seeding the id generator (fragile, breaks again when boundaries move)
- Adding `:key` (id drift is about call order, not component identity)

If the framework exposes the rendered element (Vue's `useForwardExpose` gives
`currentElement`), the DOM's own `id` after hydration is the server's value and
is the safest source of truth.

## Verifying

Force a divergence in a minimal repro rather than trying to replicate the real
app's component depth:

```vue
<script setup lang="ts">
if (import.meta.server) {
  useId(); useId(); useId(); useId(); useId()
}
</script>
```

That makes the two passes consume different numbers of ids, which is exactly
what a real async boundary does. Confirm the unpatched build fails and the
patched one passes, then verify against the real app.

## Reporting

An a11y suite that fails only in CI is usually this, not flaky tests. When you
find one, check whether the same root cause explains other "flaky in prod"
failures in the same app: one `useId` divergence commonly breaks tabs, form
labels, and described-by all at once.
