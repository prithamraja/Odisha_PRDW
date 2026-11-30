/**
 * TRIAL (2026-11-26), the Discover tab of /v2: the findings only.
 *
 * A highlights row (the first finding of each section) and then the rest as
 * the same vertical list the current page shows. The question box and the
 * insight report live on their own tab (DiscoverReportPage).
 *
 * The findings come from the same bundled feed and parser as the current
 * page (AnomaliesView at /), which is untouched.
 */
import { useMemo, useState } from "react";
import {
  ChevronDown,
  ChevronRight,
  FileSearch,
  Info,
  Sparkles,
} from "lucide-react";

import {
  interleaveBySection,
  parseReport,
  rawReport,
  splitBold,
  type Insight,
  type ReportSection,
} from "@/lib/insights-report";
import { RichText } from "./RichText";

/**
 * Split a headline into its first sentence and the rest, so a card can lead
 * with one short line. The text is not altered — the two parts join back to
 * the original. A decimal point ("Rs 51.96") never splits, because a sentence
 * break needs whitespace after the full stop.
 */
function splitFirstSentence(text: string): [string, string] {
  const match = /[.!?][”"’)]?\s+(?=[A-Z0-9“"‘(₹])/.exec(text);
  if (!match) return [text, ""];
  const cut = match.index + match[0].trimEnd().length;
  return [text.slice(0, cut), text.slice(cut).trim()];
}

/** The report's bold, plus every bare number — as on the current page. */
function FormattedText({ text, numberClass }: { text: string; numberClass: string }) {
  return (
    <>
      {splitBold(text).map((run, i) => {
        if (run.bold) {
          return (
            <strong key={i} className={numberClass}>
              {run.text}
            </strong>
          );
        }
        const parts = run.text.split(/(\b\d[\d,.]*%?\b)/g);
        return (
          <span key={i}>
            {parts.map((part, j) =>
              /^\d[\d,.]*%?$/.test(part) ? (
                <span key={j} className={numberClass}>
                  {part}
                </span>
              ) : (
                <span key={j}>{part}</span>
              )
            )}
          </span>
        );
      })}
    </>
  );
}

// --- The page head ---

function PageHead() {
  return (
    <section className="border-b border-line bg-white">
      <div className="max-w-[960px] mx-auto px-8 pt-12 pb-9">
        <div className="text-[11px] font-semibold uppercase tracking-[0.16em] text-teal-deep mb-2">
          Discover
        </div>
        <h1 className="font-display text-[34px] leading-[1.1] tracking-tight text-ink">
          This Week&rsquo;s Report
        </h1>
        <p className="text-[14px] text-muted-design mt-2 max-w-xl leading-relaxed">
          Key patterns and insights automatically identified from the department datasets.
        </p>
      </div>
    </section>
  );
}

// --- A finding as a card ---

function FindingCard({
  insight,
  featured = false,
}: {
  insight: Insight;
  featured?: boolean;
}) {
  const [open, setOpen] = useState(false);
  const [headline, rest] = splitFirstSentence(insight.leadline);
  const hasDetail = insight.bullets.length > 0;

  return (
    <article
      className={`flex flex-col rounded-xl border bg-white transition-shadow hover:shadow-[0_6px_20px_-12px_rgba(31,78,95,0.25)] ${
        featured ? "border-teal-deep/25 p-6" : "border-line p-5"
      }`}
    >
      <h3
        className={`font-display text-ink leading-snug ${
          featured ? "text-[17px]" : "text-[16px]"
        }`}
      >
        <FormattedText text={headline} numberClass="font-semibold" />
      </h3>
      {rest && (
        <p className="mt-2 text-[13px] leading-relaxed text-ink/65">
          <FormattedText text={rest} numberClass="font-semibold text-ink/80" />
        </p>
      )}

      {open && hasDetail && (
        <div className="mt-4 pt-4 border-t border-line space-y-2">
          {insight.bullets.map((line, i) => (
            <p key={i} className="text-[13px] leading-relaxed text-ink/80">
              <RichText text={line} />
            </p>
          ))}
        </div>
      )}

      {hasDetail && (
        <button
          onClick={() => setOpen(!open)}
          aria-expanded={open}
          className="mt-auto pt-4 self-start flex items-center gap-1 text-[12px] font-medium text-teal-deep hover:text-ink transition-colors"
        >
          {open ? "Hide detail" : "Show detail"}
          <ChevronDown
            size={13}
            className={`transition-transform ${open ? "rotate-180" : ""}`}
          />
        </button>
      )}
    </article>
  );
}

// --- A finding as a list row: the current page's InsightRow, plus a section label ---

function InsightRow({
  insight,
  isOpen,
  onToggle,
}: {
  insight: Insight;
  isOpen: boolean;
  onToggle: () => void;
}) {
  return (
    <div className="py-4 group">
      <button
        onClick={onToggle}
        aria-expanded={isOpen}
        className="w-full text-left flex items-start gap-3"
      >
        <div className="mt-1 text-muted-design group-hover:text-ink transition-colors">
          {isOpen ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
        </div>
        <div className="flex-1 min-w-0">
          <div className="text-[15px] leading-snug text-ink">
            <FormattedText text={insight.leadline} numberClass="font-semibold text-ink" />
          </div>
        </div>
      </button>
      {isOpen && insight.bullets.length > 0 && (
        <div className="ml-7 mt-4 pl-4 border-l-2 border-accent-saffron/40 space-y-2">
          {insight.bullets.map((line, i) => (
            <div key={i} className="flex gap-3 text-[13px] text-ink/80 leading-relaxed">
              <span className="text-muted-design mt-0.5">
                {String(i + 1).padStart(2, "0")}
              </span>
              <span>
                <RichText text={line} />
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function ReadingNoteCallout({ note, section }: { note: string; section?: string }) {
  return (
    <div className="flex gap-3 rounded-lg border border-line bg-white/60 px-4 py-3">
      <Info size={14} className="mt-0.5 shrink-0 text-muted-design" />
      <div className="min-w-0">
        <div className="mb-1 text-[11px] font-semibold uppercase tracking-[0.14em] text-muted-design">
          Reading note
          {section && <span className="font-normal normal-case"> — {section}</span>}
        </div>
        <p className="text-[13px] leading-relaxed text-ink/75">
          <RichText text={note} />
        </p>
      </div>
    </div>
  );
}

function EmptyState() {
  return (
    <div className="border border-line bg-white rounded-xl px-8 py-12 text-center">
      <div className="w-10 h-10 rounded-lg bg-ivory border border-line flex items-center justify-center mx-auto mb-4">
        <FileSearch size={17} className="text-muted-design" />
      </div>
      <h2 className="font-display text-[20px] text-ink mb-2">No insights generated yet</h2>
      <p className="text-[14px] text-muted-design leading-relaxed max-w-sm mx-auto">
        Discover renders findings produced by the MetaInsights run over the Odisha
        PR&amp;DW datasets. That run has not been completed, so there is nothing to
        show — rather than display another programme&rsquo;s findings.
      </p>
      <p className="text-[13px] text-muted-design/80 leading-relaxed max-w-sm mx-auto mt-4">
        Ask is fully available in the meantime.
      </p>
    </div>
  );
}

// --- The page ---

export function DiscoverLanding() {
  const [expanded, setExpanded] = useState<number | null>(null);

  const parsed = useMemo(
    () => (rawReport ? parseReport(rawReport) : { insights: [], sections: [] }),
    []
  );
  const sectionNames = useMemo(() => parsed.sections.map((s) => s.name), [parsed]);

  // Same order as the current feed: interleaved across sections.
  const interleaved = useMemo(
    () => interleaveBySection(parsed.insights, sectionNames),
    [parsed, sectionNames]
  );

  // Highlights: the first finding of each section — exactly the head of the
  // interleaved feed, so nothing is re-ranked.
  const highlights = interleaved.slice(0, Math.min(3, sectionNames.length));
  const highlightSet = useMemo(() => new Set(highlights), [highlights]);

  const shown: Insight[] = interleaved.filter((i) => !highlightSet.has(i));

  const notes: ReportSection[] = parsed.sections.filter((s) => s.readingNote !== null);

  return (
    <div className="flex-1 overflow-y-auto scrollbar-thin bg-ivory">
      <PageHead />

      <div className="max-w-[960px] mx-auto px-8 pb-16">
        {parsed.insights.length === 0 ? (
          <div className="pt-10">
            <EmptyState />
          </div>
        ) : (
          <>
            {/* Highlights */}
            {highlights.length > 0 && (
              <section className="pt-10">
                <div className="flex items-baseline justify-between mb-4">
                  <h2 className="flex items-center gap-2 font-display text-[22px] text-ink">
                    <Sparkles size={16} className="text-teal-deep" />
                    Highlights
                  </h2>
                  <span className="text-[12px] text-muted-design">
                    The leading finding from each section
                  </span>
                </div>
                <div className="grid gap-4 md:grid-cols-3 items-start">
                  {highlights.map((insight, i) => (
                    <FindingCard
                      key={i}
                      insight={insight}
                      featured
                    />
                  ))}
                </div>
              </section>
            )}

            {/* Priority findings */}
            <section className="pt-12">
              <div className="mb-4">
                <h2 className="font-display text-[22px] text-ink">Priority Findings</h2>
              </div>

              {/* The same vertical list as the current page. */}
              <div className="divide-y divide-line border-y border-line">
                {shown.map((insight) => {
                  const key = parsed.insights.indexOf(insight);
                  return (
                    <InsightRow
                      key={key}
                      insight={insight}
                      isOpen={expanded === key}
                      onToggle={() => setExpanded(expanded === key ? null : key)}
                    />
                  );
                })}
              </div>

              {notes.length > 0 && (
                <div className="mt-6 space-y-2">
                  {notes.map((s) => (
                    <ReadingNoteCallout
                      key={s.name}
                      note={s.readingNote!}
                      section={notes.length > 1 ? s.name : undefined}
                    />
                  ))}
                </div>
              )}
            </section>
          </>
        )}
      </div>
    </div>
  );
}
