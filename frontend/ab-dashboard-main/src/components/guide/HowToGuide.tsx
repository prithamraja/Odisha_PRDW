/**
 * TRIAL (2026-12-02), the "How to use" page of /v2: guidance for officers on
 * Research and Ask — what each is for, what it can and cannot answer, and how
 * to ask well.
 *
 * Every claim here is taken from the services themselves, not written from
 * memory. Keep it that way when either service changes:
 *   - coverage (20 GPs / 16 blocks / 9 districts, FY 2020-21..2025-26): the
 *     sample DB and the profile-sheet index;
 *   - Research's behaviour: DiscoverChat/README.md ("The three moves") and the
 *     fixed replies in DiscoverChat/assemble.py (ASK_ROUTE_MESSAGE,
 *     nothing_found, why_reframe, DECOMPOSE_SCOPE_NOTE), and up to
 *     PROFILE_MAX_PLACES (3) places per question;
 *   - Ask's topics: the brackets of Ask/query_router/template_catalog.py;
 *   - Ask's "cannot answer" list: Ask/query_router/unanswerable_catalog.py;
 *   - the Research examples: InsightSearchBar's checked examples;
 *   - the Ask examples: ChatArea's landing suggestions (gold-set PASS).
 */
import type { ReactNode } from "react";
import { ArrowRight, Check, Lightbulb, MessageSquare, Search, X } from "lucide-react";

interface HowToGuideProps {
  /** Open the Research or Ask tab. */
  onOpen: (view: "report" | "ask") => void;
}

function Section({ children, className = "" }: { children: ReactNode; className?: string }) {
  return <section className={`pt-12 ${className}`}>{children}</section>;
}

function H2({ children }: { children: ReactNode }) {
  return <h2 className="font-display text-[24px] tracking-tight text-ink mb-4">{children}</h2>;
}

function List({
  items,
  kind,
}: {
  items: ReactNode[];
  kind: "can" | "cannot" | "tip";
}) {
  const icon =
    kind === "can" ? (
      <Check size={14} className="text-teal-deep" strokeWidth={2.5} />
    ) : kind === "cannot" ? (
      <X size={14} className="text-[#A6543F]" strokeWidth={2.5} />
    ) : (
      <Lightbulb size={14} className="text-[#B08D57]" />
    );
  return (
    <ul className="space-y-2.5">
      {items.map((item, i) => (
        <li key={i} className="flex gap-3 text-[14px] leading-relaxed text-ink/85">
          <span className="mt-[3px] shrink-0">{icon}</span>
          <span>{item}</span>
        </li>
      ))}
    </ul>
  );
}

function Panel({ title, children }: { title: string; children: ReactNode }) {
  return (
    <div className="rounded-xl border border-line bg-white p-6">
      <h3 className="text-[11px] font-semibold uppercase tracking-[0.14em] text-muted-design mb-4">
        {title}
      </h3>
      {children}
    </div>
  );
}

function Q({ children }: { children: ReactNode }) {
  return <span className="text-ink">&ldquo;{children}&rdquo;</span>;
}

const WHICH_TOOL: { question: string; tool: "Research" | "Ask"; why: string }[] = [
  {
    question: "Which blocks stand out on expenditure?",
    tool: "Research",
    why: "You want to know what stands out, not a single figure.",
  },
  {
    question: "What is the total actual expenditure incurred by each GP in 2024-25?",
    tool: "Ask",
    why: "A total for each GP — a figure looked up in the records.",
  },
  {
    question: "What patterns show up in sanctions across districts?",
    tool: "Research",
    why: "A pattern across places.",
  },
  {
    question: "How many assets were created in each GP during 2024-2025?",
    tool: "Ask",
    why: "A count for each GP.",
  },
  {
    question: "Which blocks account for the shortfall?",
    tool: "Research",
    why: "Where an amount sits — it breaks the total down.",
  },
  {
    question: "Which blocks achieved 100% GPDP submission in 2024-2025?",
    tool: "Ask",
    why: "A list of places that meet a condition.",
  },
];

export function HowToGuide({ onOpen }: HowToGuideProps) {
  return (
    <div className="flex-1 overflow-y-auto scrollbar-thin bg-ivory">
      {/* Head */}
      <section className="border-b border-line bg-white">
        <div className="max-w-[960px] mx-auto px-8 pt-12 pb-9">
          <div className="text-[11px] font-semibold uppercase tracking-[0.16em] text-teal-deep mb-2">
            How to use
          </div>
          <h1 className="font-display text-[34px] leading-[1.1] tracking-tight text-ink">
            Getting answers from Research and Ask
          </h1>
          <p className="text-[14px] text-muted-design mt-2 max-w-2xl leading-relaxed">
            There are two ways to question the department data. Research explains patterns
            the analysis has found. Ask looks up figures in the records. Pick the one that
            fits your question.
          </p>
        </div>
      </section>

      <div className="max-w-[960px] mx-auto px-8 pb-20">
        {/* The two tools */}
        <Section>
          <div className="grid gap-4 md:grid-cols-2">
            <div className="rounded-xl border border-line bg-white p-6 flex flex-col">
              <div className="flex items-center gap-2 mb-3">
                <div className="w-8 h-8 rounded-lg bg-teal-deep/10 flex items-center justify-center">
                  <Search size={15} className="text-teal-deep" />
                </div>
                <h3 className="font-display text-[20px] text-ink">Research</h3>
              </div>
              <p className="text-[14px] leading-relaxed text-ink/80">
                Writes a short report on a pattern: what stands out, where, and how it
                compares. It is built only from findings the analysis has already made, and
                every number in it links back to its source.
              </p>
              <p className="text-[13px] text-muted-design mt-3">
                Best for: <Q>what stands out</Q>, <Q>what patterns</Q>, <Q>what is unusual</Q>,{" "}
                <Q>where does the gap sit</Q>.
              </p>
              <button
                type="button"
                onClick={() => onOpen("report")}
                className="mt-auto pt-5 self-start inline-flex items-center gap-1.5 text-[13px] font-medium text-teal-deep hover:text-ink transition-colors"
              >
                Open Research <ArrowRight size={13} />
              </button>
            </div>

            <div className="rounded-xl border border-line bg-white p-6 flex flex-col">
              <div className="flex items-center gap-2 mb-3">
                <div className="w-8 h-8 rounded-lg bg-teal-deep/10 flex items-center justify-center">
                  <MessageSquare size={15} className="text-teal-deep" />
                </div>
                <h3 className="font-display text-[20px] text-ink">Ask</h3>
              </div>
              <p className="text-[14px] leading-relaxed text-ink/80">
                Answers questions about the records themselves: a figure, a count, a total
                or a list, usually as a table you can sort, chart or download.
              </p>
              <p className="text-[13px] text-muted-design mt-3">
                Best for: <Q>how many</Q>, <Q>how much</Q>, <Q>which GPs</Q>,{" "}
                <Q>compare 2023-24 and 2024-25</Q>.
              </p>
              <button
                type="button"
                onClick={() => onOpen("ask")}
                className="mt-auto pt-5 self-start inline-flex items-center gap-1.5 text-[13px] font-medium text-teal-deep hover:text-ink transition-colors"
              >
                Open Ask <ArrowRight size={13} />
              </button>
            </div>
          </div>

          <p className="mt-4 text-[13px] text-muted-design">
            You can also ask Ask questions on the Research page: once a report is generated,
            a box under it takes questions about the records.
          </p>
        </Section>

        {/* Which one */}
        <Section>
          <H2>Which one should I use?</H2>
          <div className="rounded-xl border border-line bg-white overflow-hidden">
            {WHICH_TOOL.map((row, i) => (
              <div
                key={i}
                className={`grid grid-cols-[1fr_auto] md:grid-cols-[1.4fr_110px_1fr] gap-x-6 gap-y-1 px-6 py-4 items-baseline ${
                  i > 0 ? "border-t border-line" : ""
                }`}
              >
                <div className="text-[14px] text-ink">{row.question}</div>
                <div>
                  <span
                    className={`inline-block rounded-full px-2.5 py-0.5 text-[12px] font-medium ${
                      row.tool === "Research"
                        ? "bg-teal-deep/10 text-teal-deep"
                        : "bg-ink/[0.06] text-ink/80"
                    }`}
                  >
                    {row.tool}
                  </span>
                </div>
                <div className="col-span-2 md:col-span-1 text-[13px] text-muted-design">
                  {row.why}
                </div>
              </div>
            ))}
          </div>
          <p className="mt-3 text-[13px] text-muted-design">
            If you ask Research for a figure, it will say the question is one for Ask and
            offer to send it there, so you do not have to type it again.
          </p>
        </Section>

        {/* Research */}
        <Section>
          <H2>Research</H2>
          <div className="grid gap-4 md:grid-cols-2">
            <Panel title="What it can answer">
              <List
                kind="can"
                items={[
                  "What stands out across GPs, blocks or districts — for spending, sanctions, plans, funds, payments and works.",
                  "Patterns over time: rising or falling trends, recurring cycles, sudden changes.",
                  <>
                    Where an amount sits — for example <Q>which blocks account for the
                    shortfall?</Q> or <Q>break it down by year</Q>.
                  </>,
                  "Up to three named places in one question, using a summary of each place as well as the findings.",
                  "Follow-up questions about the report on screen.",
                ]}
              />
            </Panel>
            <Panel title="What it can’t answer">
              <List
                kind="cannot"
                items={[
                  <>
                    Single figures, counts or lists. Those are for Ask, and Research will
                    say so.
                  </>,
                  <>
                    <strong className="font-semibold">Why</strong> something happened. It
                    shows what the data shows and where to look next, but it does not
                    measure causes.
                  </>,
                  <>
                    Topics the analysis has not covered. It replies{" "}
                    <Q>The current analysis has nothing on this</Q> rather than stretching a
                    weak match.
                  </>,
                  "New calculations. It does not work out new percentages, totals or differences — every number comes from a finding that already exists.",
                ]}
              />
            </Panel>
          </div>
          <div className="mt-4">
            <Panel title="Tips">
              <List
                kind="tip"
                items={[
                  <>
                    Ask about a pattern, not a number: <Q>Which blocks stand out on
                    expenditure?</Q> works better than <Q>What did Kalimela spend?</Q>
                  </>,
                  "Name the place or topic you care about — the report stays closer to it.",
                  "Hover over any number in a report to see the finding it came from.",
                  "Use Download PDF at the bottom of a report to save or share it.",
                ]}
              />
            </Panel>
          </div>
        </Section>

        {/* Ask */}
        <Section>
          <H2>Ask</H2>
          <div className="grid gap-4 md:grid-cols-2">
            <Panel title="What it can answer">
              <List
                kind="can"
                items={[
                  "GPDP planning: uploads and submissions, planned activities, themes and focus areas.",
                  "Budgets and funds: funding sources, tied and untied funds, schemes.",
                  "Expenditure, administrative approvals and sanctions.",
                  "Progress: activity status, completion, assets created.",
                  "Sanitation (SBM): household latrines, solid and grey water management, operation and maintenance.",
                  "Year-on-year and place-to-place comparisons, exceptions (for example, works marked complete with no spending) and gaps in the records.",
                ]}
              />
            </Panel>
            <Panel title="What it can’t answer">
              <List
                kind="cannot"
                items={[
                  "Splits by plan tier (Zilla Parishad, block or GP plans) — only GP plans are in the records.",
                  "Dates for each stage of a work, how long a work was planned to take, or when a work was suspended — these are not recorded.",
                  "Fund allocations (resource envelopes) — there is no allocation table.",
                  "Panchayat Advancement Index (PAI) grades or scores.",
                  "Most beneficiary questions — beneficiary details are largely missing from the records.",
                  "Why something happened.",
                ]}
              />
              <p className="mt-4 text-[13px] text-muted-design">
                When Ask cannot match a question, it says so and suggests questions it can
                answer.
              </p>
            </Panel>
          </div>
          <div className="mt-4">
            <Panel title="Tips">
              <List
                kind="tip"
                items={[
                  <>
                    Say the year, and the place if you have one in mind: <Q>How many assets
                    were created in each GP during 2024-2025?</Q> If you leave the year out,
                    Ask will offer the latest years to pick from.
                  </>,
                  <>
                    You can follow up on the last answer without repeating the whole
                    question. If Ask treats a new question as a follow-up by mistake,
                    choose <Q>Ask as a new question instead</Q>.
                  </>,
                  "Under each answer you can change the date range, switch the table to a chart, or download it as a CSV.",
                  "Each answer starts by repeating the question Ask actually answered. Check that it matches what you meant before relying on the figures.",
                ]}
              />
            </Panel>
          </div>
        </Section>

        {/* The data */}
        <Section>
          <H2>About the data</H2>
          <div className="rounded-xl border border-line bg-white p-6">
            <p className="text-[14px] leading-relaxed text-ink/85">
              Both tools use the same records: a sample of{" "}
              <strong className="font-semibold">20 Gram Panchayats in 16 blocks across 9
              districts</strong>, for the financial years{" "}
              <strong className="font-semibold">2020-21 to 2025-26</strong>. They do not
              cover every GP in Odisha, so a total is a total for the sample.
            </p>
            <div className="mt-5 pt-5 border-t border-line">
              <h3 className="text-[11px] font-semibold uppercase tracking-[0.14em] text-muted-design mb-4">
                Good to know
              </h3>
              <List
                kind="tip"
                items={[
                  "A zero can mean that nothing happened or that nothing was recorded — the data cannot tell the two apart.",
                  "Only 17 activities are marked as completed in the whole sample, and completion was hardly recorded after 2022-23. Completion figures show how works were recorded, not how many were delivered.",
                  "Activity counts rise about eightfold from 2023-24. That is when training, campaigns and services planned without a cost began to be recorded — a change in reporting, not in activity.",
                  "Sanction records exist for about one in six activities, so figures based on sanctions describe only those. An activity with no sanction record is not shown to be unapproved — the record is just missing.",
                ]}
              />
            </div>
          </div>
        </Section>
      </div>
    </div>
  );
}
