/**
 * Content collections. `essays` holds long-form pieces published under the Myths, History,
 * and Leadership pillars (specs/003-essay-publishing). Each file's path is its identity:
 * `src/content/essays/<pillar>/<slug>.md` — the route derives `pillar`/`slug` from that path
 * (see `src/pages/[pillar]/[slug].astro`), so two essays can never collide on a URL; the
 * filesystem makes that structurally impossible rather than something checked at build time.
 * Schema failures fail `astro build` with the offending file named, the same guarantee
 * `src/data/guards.ts` gives typed data.
 *
 * `thoughts` holds short, unfiled notes — deliberately not part of the pillar/essay system:
 * no dek, no tldr, no per-entry URL. `src/pages/thoughts/index.astro` lists every entry on
 * one feed page.
 */
import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const essays = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/essays" }),
  schema: z.object({
    title: z.string().min(1),
    /** Publication date. The homepage shows the most recent essays per pillar by this. */
    date: z.coerce.date(),
    dek: z.string().min(1),
    tldr: z.object({
      summary: z.string().min(1),
      points: z.array(z.string().min(1)).min(2).max(4),
    }),
    references: z.array(z.string().min(1)).optional(),
    /**
     * Set on every essay about Athenian democracy: the period it covers, in years BC.
     * Shows the shared timeline with that period highlighted.
     */
    athensTimeline: z
      .object({
        from: z.number().int().positive(),
        to: z.number().int().positive(),
      })
      .refine(
        ({ from, to }) => from >= to,
        "BC years count down: from must be >= to",
      )
      .optional(),
  }),
});

const thoughts = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/thoughts" }),
  schema: z.object({
    title: z.string().min(1),
    date: z.coerce.date(),
  }),
});

export const collections = { essays, thoughts };
