/**
 * TRIAL (2026-11-29), the "Report" tab of /v2: the question box and the
 * insight report, on a page of their own, with an Ask chat under the report
 * for questions about the records. The Discover tab holds only the findings.
 *
 * Same behaviour as the current page's question box (AnomaliesView): the same
 * DiscoverChat call with the same session and the same examples, and the same
 * InsightReport card.
 */
import { useCallback, useEffect, useRef, useState } from "react";
import { CornerDownLeft, Loader2, Search } from "lucide-react";

import { ChatInput } from "@/components/chat/ChatInput";
import { MessageBubble } from "@/components/chat/MessageBubble";
import { TypingIndicator } from "@/components/chat/TypingIndicator";
import { useAskChat } from "@/hooks/use-ask-chat";
import { askDiscover } from "@/services/discover-api";
import { InsightReport, type ReportState } from "./InsightReport";

// Same examples as InsightSearchBar — each one was checked against the live
// corpus.
const EXAMPLES = [
  "Which blocks stand out on expenditure?",
  "What patterns show up in sanctions across districts?",
  "What is unusual about water supply works?",
];

// Same key as AnomaliesView, so a DiscoverChat session carries across pages.
const DISCOVER_SESSION_KEY = "discoverchat-session-id";

function getOrCreateDiscoverSessionId() {
  const existing = sessionStorage.getItem(DISCOVER_SESSION_KEY);
  if (existing) return existing;
  const sessionId = crypto.randomUUID();
  sessionStorage.setItem(DISCOVER_SESSION_KEY, sessionId);
  return sessionId;
}

// The chat under the report is its own Ask conversation, with its own backend
// session — separate from the Ask tab's, so follow-ups never cross over.
const REPORT_ASK_SESSION_KEY = "ask-session-id-report";

/**
 * Ask, under the report: the same answers, tables and controls as the Ask
 * tab (MessageBubble, ChatInput), in a card rather than a full page.
 */
function ReportAskChat({ chat }: { chat: ReturnType<typeof useAskChat> }) {
  const endRef = useRef<HTMLDivElement>(null);
  const hasMessages = chat.messages.length > 0;

  // Keep the newest exchange in view; nothing moves before the first question.
  useEffect(() => {
    if (hasMessages) endRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [chat.messages.length, chat.isLoading, hasMessages]);

  return (
    <div className="rounded-xl border border-line bg-white overflow-hidden">
      <div className={`px-6 pt-5 pb-4 ${hasMessages ? "border-b border-line" : ""}`}>
        <div className="text-[11px] font-semibold uppercase tracking-[0.14em] text-teal-deep mb-1">
          Ask
        </div>
        <h2 className="font-display text-[20px] text-ink">Ask a question about the data</h2>
        <p className="text-[13px] text-muted-design mt-1">
          Answers come from the department records, the same way as on the Ask tab.
        </p>
      </div>

      {hasMessages && (
        <div className="px-6 py-6 space-y-6">
          {chat.messages.map((msg) => (
            <MessageBubble
              key={msg.id}
              message={msg}
              onDateRangeUpdate={chat.handleDateRangeUpdate}
              onSend={chat.isLoading ? undefined : chat.handleSend}
              onAskAsNewQuestion={chat.isLoading ? undefined : chat.handleAskAsNewQuestion}
            />
          ))}
          {chat.isLoading && <TypingIndicator />}
        </div>
      )}

      <ChatInput onSend={chat.handleSend} disabled={chat.isLoading} />
      <div ref={endRef} />
    </div>
  );
}

export function DiscoverReportPage() {
  const [value, setValue] = useState("");
  const [report, setReport] = useState<ReportState | null>(null);
  const [sessionId] = useState(getOrCreateDiscoverSessionId);
  const inFlight = useRef(0);
  const isLoading = report?.status === "loading";
  const chat = useAskChat(REPORT_ASK_SESSION_KEY);
  const { handleSend: sendToChat } = chat;

  // DiscoverChat declines a records question rather than answering it; the
  // decline's button sends the question, unchanged, to the chat below.
  const handleRouteToAsk = useCallback(
    (question: string) => void sendToChat(question),
    [sendToChat]
  );

  // Identical to AnomaliesView.handleSearch.
  const handleSearch = useCallback(
    async (question: string) => {
      const request = ++inFlight.current;
      setReport({ question, status: "loading" });
      try {
        const response = await askDiscover(question, { session_id: sessionId });
        if (inFlight.current !== request) return;
        setReport({ question, status: "done", response });
      } catch (err) {
        if (inFlight.current !== request) return;
        setReport({
          question,
          status: "error",
          error:
            err instanceof Error
              ? err.message
              : "Something went wrong. Please try again.",
        });
      }
    },
    [sessionId]
  );

  const handleDismiss = useCallback(() => {
    inFlight.current++;
    setReport(null);
  }, []);

  const submit = (question: string) => {
    const trimmed = question.trim();
    if (!trimmed || isLoading) return;
    setValue(trimmed);
    void handleSearch(trimmed);
  };

  return (
    <div className="flex-1 overflow-y-auto scrollbar-thin bg-ivory">
      <section className="border-b border-line bg-white">
        <div className="max-w-[860px] mx-auto px-8 pt-14 pb-10 text-center">
          <div className="text-[11px] font-semibold uppercase tracking-[0.16em] text-teal-deep mb-3">
            Insight report
          </div>
          <h1 className="font-display text-[38px] leading-[1.1] tracking-tight text-ink">
            What would you like a report on?
          </h1>
          <p className="text-[14px] text-muted-design mt-3 max-w-lg mx-auto leading-relaxed">
            Ask about a pattern across plans, works, funds or expenditure. The report
            is built from findings already mined from the department datasets.
          </p>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              submit(value);
            }}
            className="mt-8 max-w-[760px] mx-auto flex items-center gap-3 bg-white border border-line rounded-2xl pl-5 pr-2 py-2 shadow-[0_1px_2px_rgba(26,26,26,0.04),0_8px_24px_-12px_rgba(31,78,95,0.18)] focus-within:border-teal-deep/50 transition-colors"
          >
            <Search size={18} className="text-muted-design shrink-0" />
            <input
              type="text"
              value={value}
              onChange={(e) => setValue(e.target.value)}
              placeholder="Ask a question to generate an insight report"
              disabled={isLoading}
              aria-label="Ask a question to generate an insight report"
              className="flex-1 min-w-0 h-11 bg-transparent text-[15px] text-ink placeholder:text-muted-design outline-none disabled:opacity-50"
            />
            <button
              type="submit"
              disabled={isLoading || !value.trim()}
              className="shrink-0 h-10 px-4 rounded-xl bg-teal-deep hover:bg-teal-deep/90 text-ivory text-[13px] font-medium flex items-center gap-1.5 transition-colors disabled:opacity-40 disabled:cursor-not-allowed"
            >
              {isLoading ? (
                <>
                  <Loader2 size={13} className="animate-spin" />
                  Generating
                </>
              ) : (
                <>
                  Generate report
                  <CornerDownLeft size={13} strokeWidth={2.25} />
                </>
              )}
            </button>
          </form>

          <div className="mt-4 flex flex-wrap items-center justify-center gap-2">
            <span className="text-[12px] text-muted-design mr-1">Try</span>
            {EXAMPLES.map((example) => (
              <button
                key={example}
                type="button"
                onClick={() => submit(example)}
                disabled={isLoading}
                className="text-[12px] text-ink/75 bg-ivory hover:bg-white border border-line hover:border-ink/25 rounded-full px-3 py-1 transition-colors disabled:opacity-50"
              >
                {example}
              </button>
            ))}
          </div>
        </div>
      </section>

      {(report || chat.messages.length > 0) && (
        <div className="max-w-[860px] mx-auto px-8 pt-8 pb-16 space-y-6">
          {report && (
            <InsightReport
              state={report}
              onDismiss={handleDismiss}
              onRouteToAsk={handleRouteToAsk}
            />
          )}
          {/* Offered once a report has been asked for; kept if the report is
              closed, so a conversation is never thrown away with it. */}
          <ReportAskChat chat={chat} />
        </div>
      )}
    </div>
  );
}
