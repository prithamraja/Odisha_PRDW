// TRIAL (2026-11-26): AppHeader for pages/DiscoverFirst.tsx — Discover first,
// then Report (the question box and insight report), then Ask.
import { CircleHelp, Landmark } from "lucide-react";

// "guide" is the How to use page: opened from its own link, not a tab.
export type ModeV2 = "discover" | "report" | "ask" | "guide";
type Mode = ModeV2;

interface AppHeaderV2Props {
  activeView: Mode;
  onViewChange: (view: Mode) => void;
}

// Track (the choropleth explorer) is a deliberate omission, not an oversight:
// it is a separate workstream and gets its own phase.
const navItems: { id: Mode; label: string }[] = [
  { id: "discover", label: "Discover" },
  { id: "report", label: "Research" },
  { id: "ask", label: "Ask" },
];

export function AppHeaderV2({ activeView, onViewChange }: AppHeaderV2Props) {
  return (
    <header className="h-14 border-b border-line bg-white flex items-center px-6 sticky top-0 z-10">
      {/* Brand */}
      <div className="flex items-center gap-2.5">
        <div className="w-7 h-7 rounded-sm bg-teal-deep flex items-center justify-center">
          <Landmark size={15} className="text-ivory" strokeWidth={2.25} />
        </div>
        <div className="leading-tight">
          <div className="font-display text-[15px] font-medium tracking-tight">
            PR&amp;DW Decision Aid
          </div>
        </div>
        <div className="w-px h-5 bg-line mx-3" />
        <div className="text-xs text-muted-design">
          <span className="font-medium text-ink/70">Odisha</span>
          <span className="mx-1.5 text-line">·</span>
          Panchayati Raj &amp; Drinking Water Department
        </div>
      </div>

      {/* Segmented nav — on the right: with three tabs, a centred bar runs
          into the department name on a laptop-width screen. */}
      <button
        type="button"
        onClick={() => onViewChange("guide")}
        aria-current={activeView === "guide" ? "page" : undefined}
        className={`ml-auto mr-4 inline-flex items-center gap-1.5 text-sm transition-colors ${
          activeView === "guide"
            ? "text-ink font-medium"
            : "text-muted-design hover:text-ink"
        }`}
      >
        <CircleHelp size={15} />
        How to use
      </button>

      <nav
        role="tablist"
        className="flex items-center gap-0.5 bg-ivory border border-line rounded-lg p-1"
      >
        {navItems.map((item) => {
          const active = activeView === item.id;
          return (
            <button
              key={item.id}
              role="tab"
              aria-selected={active}
              onClick={() => onViewChange(item.id)}
              className={`px-4 py-1.5 text-sm rounded-md transition-all ${
                active
                  ? "bg-white text-ink font-medium shadow-sm border border-line"
                  : "text-muted-design hover:text-ink hover:bg-white/60"
              }`}
            >
              {item.label}
            </button>
          );
        })}
      </nav>
    </header>
  );
}
