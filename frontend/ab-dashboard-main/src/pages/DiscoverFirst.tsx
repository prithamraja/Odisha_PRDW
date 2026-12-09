/**
 * TRIAL (2026-11-26), served at /v2: the same app with three tabs — Discover
 * (the findings; the landing page), Research (the question box, the insight
 * report and an Ask chat under it; view id "report") and Ask — plus a How to
 * use page (view id "guide") opened from the header. Built from
 * pages/Index.tsx -- the Ask logic is unchanged, now in hooks/use-ask-chat.ts.
 * pages/Index.tsx at / is untouched.
 */
import { useState } from "react";
import { ChatArea } from "@/components/chat/ChatArea";
import { AppHeaderV2, type ModeV2 } from "@/components/layout/AppHeaderV2";
import { DiscoverLanding } from "@/components/insights/DiscoverLanding";
import { DiscoverReportPage } from "@/components/insights/DiscoverReportPage";
import { HowToGuide } from "@/components/guide/HowToGuide";
import { useAskChat } from "@/hooks/use-ask-chat";

type ActiveView = ModeV2;

const DiscoverFirst = () => {
  const [activeView, setActiveView] = useState<ActiveView>("discover");
  // Same session key as pages/Index.tsx, so the Ask tab is the same Ask
  // conversation it has always been.
  const ask = useAskChat("ask-session-id");

  return (
    <div className="flex h-screen overflow-hidden bg-ivory">
      <main className="flex flex-1 flex-col min-w-0">
        <AppHeaderV2 activeView={activeView} onViewChange={setActiveView} />
        {/* On Ask, the trial wears a white background. ChatArea is shared with
            the current page, so instead of editing it, its two ivory scroll
            areas (the landing and the conversation) are overridden here. */}
        <div
          className={`flex-1 min-h-0 flex flex-col ${
            activeView === "ask" ? "bg-white [&_.overflow-y-auto.bg-ivory]:bg-white" : ""
          }`}
        >
          {activeView === "ask" && (
            <ChatArea
              messages={ask.messages}
              isLoading={ask.isLoading}
              onSend={ask.handleSend}
              onAskAsNewQuestion={ask.handleAskAsNewQuestion}
              onDateRangeUpdate={ask.handleDateRangeUpdate}
              currentFrame={ask.currentFrame}
              onContextJumpBack={ask.handleContextJumpBack}
              onContextReset={ask.handleContextReset}
            />
          )}
          {/* Discover and Report stay mounted while hidden, so a generated
              report (and an open finding) is still there on coming back. */}
          <div className={activeView === "discover" ? "flex-1 min-h-0 flex flex-col" : "hidden"}>
            <DiscoverLanding />
          </div>
          <div className={activeView === "report" ? "flex-1 min-h-0 flex flex-col" : "hidden"}>
            <DiscoverReportPage />
          </div>
          {activeView === "guide" && <HowToGuide onOpen={setActiveView} />}
        </div>
      </main>
    </div>
  );
};

export default DiscoverFirst;
