/**
 * TRIAL (2026-11-29): the Ask conversation as a hook, for the /v2 trial page.
 *
 * The logic is pages/Index.tsx's, unchanged: the same calls, the same
 * follow-up escape, the same date-range re-send. Lifted into a hook so the
 * trial can run two independent Ask conversations — the Ask tab, and the chat
 * under a generated report on the Report tab — each with its own backend
 * session, so a follow-up in one is never read against the other.
 *
 * pages/Index.tsx keeps its own copy and is untouched.
 */
import { useCallback, useState } from "react";
import { popContext, resetContext, sendMessage } from "@/services/api";
import type { ContextFrame, Message } from "@/types/chat";

function generateId() {
  return crypto.randomUUID();
}

function getOrCreateSessionId(storageKey: string) {
  const existing = sessionStorage.getItem(storageKey);
  if (existing) return existing;
  const sessionId = crypto.randomUUID();
  sessionStorage.setItem(storageKey, sessionId);
  return sessionId;
}

/** @param storageKey where the conversation's backend session id is kept. */
export function useAskChat(storageKey: string) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [currentFrame, setCurrentFrame] = useState<ContextFrame | null>(null);
  const [sessionId] = useState(() => getOrCreateSessionId(storageKey));

  // `resetContext` is the escape from a follow-up reading: it clears the frame
  // AND the pending state before the message is classified, so the same words
  // route standalone. The correction is APPENDED — the exchange that was read
  // as a follow-up stays on screen above it, which is what makes it auditable.
  const handleSend = useCallback(
    async (content: string, fromChip?: boolean, resetContext?: boolean) => {
      const userMsg: Message = {
        id: generateId(),
        role: "user",
        content,
        timestamp: Date.now(),
      };
      setMessages((prev) => [...prev, userMsg]);
      setIsLoading(true);

      try {
        const res = await sendMessage(content, {
          session_id: sessionId,
          from_chip: fromChip,
          reset_context: resetContext,
        });
        const botMsg: Message = {
          id: generateId(),
          role: "assistant",
          content: res.answer,
          timestamp: Date.now(),
          tier: res.tier,
          result: res.result,
          context_frame: res.context_frame,
          date_range: res.date_range,
          date_filter_applied: res.date_filter_applied,
          originalQuery: content,
          clarification: res.clarification,
          suggestions: res.suggestions,
          interpretation: res.interpretation,
        };
        setMessages((prev) => [...prev, botMsg]);
        setCurrentFrame(res.context_frame ?? null);
      } catch (err) {
        const errorMsg: Message = {
          id: generateId(),
          role: "assistant",
          content: "",
          timestamp: Date.now(),
          error:
            err instanceof Error
              ? `Failed to get response: ${err.message}`
              : "Something went wrong. Please try again.",
        };
        setMessages((prev) => [...prev, errorMsg]);
      } finally {
        setIsLoading(false);
      }
    },
    [sessionId]
  );

  // "Ask as a new question instead" — re-send WHAT THE USER TYPED, not the
  // echoed catalogue phrasing, with the context reset. Re-sending the echo
  // would silently substitute a question they never asked.
  const handleAskAsNewQuestion = useCallback(
    (text: string) => handleSend(text, false, true),
    [handleSend]
  );

  // The backend pops one frame at a time; jumping to an older entry in the
  // history rail means popping repeatedly, showing only the frame we land on.
  const handleContextJumpBack = useCallback(
    async (steps: number) => {
      if (steps < 1) return;
      setIsLoading(true);
      try {
        let res = await popContext(sessionId);
        for (let i = 1; i < steps; i++) {
          res = await popContext(sessionId);
        }
        const botMsg: Message = {
          id: generateId(),
          role: "assistant",
          content: res.answer,
          timestamp: Date.now(),
          tier: res.tier,
          result: res.result,
          context_frame: res.context_frame,
          suggestions: res.suggestions,
        };
        setMessages((prev) => [...prev, botMsg]);
        setCurrentFrame(res.context_frame ?? null);
      } catch {
        // No earlier frame — leave the conversation as is
      } finally {
        setIsLoading(false);
      }
    },
    [sessionId]
  );

  const handleContextReset = useCallback(async () => {
    try {
      await resetContext(sessionId);
    } catch {
      // Reset is best-effort; the next question replaces the frame anyway
    }
    setCurrentFrame(null);
  }, [sessionId]);

  const handleDateRangeUpdate = useCallback(
    async (messageId: string, startDate: string, endDate: string) => {
      const targetMsg = messages.find((m) => m.id === messageId);
      if (!targetMsg?.originalQuery) return;

      setIsLoading(true);
      try {
        const res = await sendMessage(targetMsg.originalQuery, {
          session_id: sessionId,
          start_date: startDate,
          end_date: endDate,
        });
        setMessages((prev) =>
          prev.map((m) =>
            m.id === messageId
              ? {
                  ...m,
                  content: res.answer,
                  tier: res.tier,
                  context_frame: res.context_frame,
                  result: res.result,
                  date_range: res.date_range,
                  // Re-sent through the classifier, so the reading can differ
                  // from the one this message carried. Leaving the old marker
                  // in place would caption the new answer with the old reading.
                  interpretation: res.interpretation,
                  timestamp: Date.now(),
                }
              : m
          )
        );
        setCurrentFrame(res.context_frame ?? null);
      } catch (err) {
        // Keep existing message on error
      } finally {
        setIsLoading(false);
      }
    },
    [messages, sessionId]
  );

  return {
    messages,
    isLoading,
    currentFrame,
    handleSend,
    handleAskAsNewQuestion,
    handleContextJumpBack,
    handleContextReset,
    handleDateRangeUpdate,
  };
}
