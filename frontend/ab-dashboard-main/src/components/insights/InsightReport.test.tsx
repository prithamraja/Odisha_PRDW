import { describe, expect, it } from "vitest";
import { fireEvent, render, screen, within } from "@testing-library/react";

import { InsightReport, type ReportState } from "./InsightReport";
import { configureDiscoverApi, type DiscoverChatResponse } from "@/services/discover-api";

const STAMP = "as of 2026-08-17";

/**
 * A two-sentence answer with one bound figure, in exactly the shape
 * `DiscoverChat/render.py` emits — the `dc-cite` span, its `data-finding-id`,
 * and the `↗` anchor it always appends.
 */
const ANSWER =
  "Kalimela recorded the highest number of completed activities in 4 of 6 " +
  `fiscal years.\n\n(${STAMP})`;

const ANSWER_HTML =
  '<div class="dc-answer">\n  <p>Kalimela recorded the highest number of ' +
  'completed activities in <span class="dc-cite" data-finding-id="1-02147" ' +
  'data-record-url="/record/1-02147" title="t">4' +
  '<a class="dc-cite-link" href="/record/1-02147">&#8599;</a></span> of ' +
  '<span class="dc-cite" data-finding-id="1-02147" ' +
  'data-record-url="/record/1-02147" title="t">6' +
  '<a class="dc-cite-link" href="/record/1-02147">&#8599;</a></span> fiscal ' +
  `years.</p>\n  <p class="dc-stamp">(${STAMP})</p>\n</div>`;

const CITATIONS = {
  "1-02147": {
    id: "1-02147",
    sentence: "Across most fiscal_year values (4/6), Kalimela has the highest",
    display_sentence:
      "Across most fiscal years (4/6), Kalimela has the highest activities completed among Gram Panchayats",
    scope: "all records in this table",
    standing: "not in the ranked shortlist",
    view: "Activity Lifecycle",
    is_decomposition: false,
    stamp: STAMP,
    url: "/record/1-02147",
  },
};

function response(overrides: Partial<DiscoverChatResponse> = {}): DiscoverChatResponse {
  return {
    answer: ANSWER,
    move: "retrieve",
    session_id: "d1",
    turn_id: "t1",
    findings: [],
    routing: {},
    retrieval: { judge: { source: "judge" } },
    prose: {},
    stamp: STAMP,
    answer_tagged: "",
    citations: CITATIONS,
    answer_html: ANSWER_HTML,
    ...overrides,
  };
}

function done(overrides: Partial<DiscoverChatResponse> = {}): ReportState {
  return {
    question: "What should I know about Kalimela?",
    status: "done",
    response: response(overrides),
  };
}

const NOTICE = /selection step was unavailable/i;

describe("InsightReport hover-to-source", () => {
  it("makes each bound figure a focusable hover target, and nothing else", () => {
    const { container } = render(
      <InsightReport state={done()} onDismiss={() => {}} />
    );

    // The two numerals the service bound, and no other body text.
    const spans = container.querySelectorAll("[role=button][data-finding-id]");
    expect([...spans].map((s) => s.textContent)).toEqual(["4", "6"]);
    expect([...spans].map((s) => s.getAttribute("data-finding-id"))).toEqual([
      "1-02147",
      "1-02147",
    ]);
  });

  it("keeps the sentence readable with the figures in place", () => {
    const { container } = render(
      <InsightReport state={done()} onDismiss={() => {}} />
    );
    expect(container.textContent).toContain(
      "Kalimela recorded the highest number of completed activities in 4 of 6 fiscal years."
    );
  });

  it("opens the card on hover with the finding's own sentence and a record link", () => {
    configureDiscoverApi({ baseUrl: "http://localhost:8100" });
    render(<InsightReport state={done()} onDismiss={() => {}} />);

    const figure = document.querySelector<HTMLElement>(
      '[role="button"][data-finding-id="1-02147"]'
    )!;
    fireEvent.mouseEnter(figure);

    const card = screen.getByRole("tooltip");
    expect(within(card).getByText(/Across most fiscal years \(4\/6\)/)).toBeTruthy();
    expect(within(card).getByText(/all records in this table/)).toBeTruthy();
    expect(within(card).getByText(/not in the ranked shortlist/)).toBeTruthy();
    expect(card.textContent).toContain(STAMP);

    const link = within(card).getByRole("link", { name: /Open record/ });
    // A path from the service is resolved against the DISCOVER base, and the
    // readable view is what an officer should land on.
    expect(link.getAttribute("href")).toBe(
      "http://localhost:8100/record/1-02147?format=html"
    );
    expect(link.getAttribute("target")).toBe("_blank");
  });

  it("opens on keyboard focus and closes on Escape", () => {
    render(<InsightReport state={done()} onDismiss={() => {}} />);

    const figure = document.querySelector<HTMLElement>(
      '[role="button"][data-finding-id="1-02147"]'
    )!;
    fireEvent.focus(figure);
    expect(screen.getByRole("tooltip")).toBeTruthy();
    expect(figure.getAttribute("aria-expanded")).toBe("true");

    fireEvent.keyDown(document, { key: "Escape" });
    expect(screen.queryByRole("tooltip")).toBeNull();
  });

  it("opens from the keyboard with Enter and Space, and wraps like text (WP-D13 Fix 7)", () => {
    render(<InsightReport state={done()} onDismiss={() => {}} />);

    const figure = document.querySelector<HTMLElement>(
      '[role="button"][data-finding-id="1-02147"]'
    )!;
    // A span, not a <button>: a browser never splits a button across lines.
    expect(figure.tagName).toBe("SPAN");
    expect(figure.tabIndex).toBe(0);

    fireEvent.keyDown(figure, { key: "Enter" });
    expect(screen.getByRole("tooltip")).toBeTruthy();
    expect(figure.getAttribute("aria-expanded")).toBe("true");

    fireEvent.keyDown(document, { key: "Escape" });
    expect(screen.queryByRole("tooltip")).toBeNull();

    const space = fireEvent.keyDown(figure, { key: " " });
    expect(screen.getByRole("tooltip")).toBeTruthy();
    // Space is handled, so it does not also scroll the page.
    expect(space).toBe(false);

    // Other keys do nothing.
    fireEvent.keyDown(document, { key: "Escape" });
    fireEvent.keyDown(figure, { key: "a" });
    expect(screen.queryByRole("tooltip")).toBeNull();
  });

  it("shows one card at a time", () => {
    render(<InsightReport state={done()} onDismiss={() => {}} />);

    const [first, second] = document.querySelectorAll<HTMLElement>(
      "[role=button][data-finding-id]"
    );
    fireEvent.click(first);
    fireEvent.click(second);

    expect(screen.getAllByRole("tooltip")).toHaveLength(1);
    expect(second.getAttribute("aria-expanded")).toBe("true");
    expect(first.getAttribute("aria-expanded")).toBe("false");
  });

  it("renders plain text when the service sends no markup", () => {
    const { container } = render(
      <InsightReport
        state={done({ answer_html: undefined, citations: undefined })}
        onDismiss={() => {}}
      />
    );

    expect(container.querySelectorAll("[role=button][data-finding-id]")).toHaveLength(0);
    expect(container.textContent).toContain(
      "Kalimela recorded the highest number of completed activities in 4 of 6 fiscal years."
    );
  });
});

describe("InsightReport fallback-selection notice", () => {
  it("appears when the judge was unreachable", () => {
    render(
      <InsightReport
        state={done({ retrieval: { judge: { source: "fallback-threshold" } } })}
        onDismiss={() => {}}
      />
    );
    expect(screen.getByText(NOTICE)).toBeTruthy();
  });

  it("does not appear when the judge ran", () => {
    render(<InsightReport state={done()} onDismiss={() => {}} />);
    expect(screen.queryByText(NOTICE)).toBeNull();
  });

  it("does not appear when the service says nothing about the judge", () => {
    render(
      <InsightReport state={done({ retrieval: {} })} onDismiss={() => {}} />
    );
    expect(screen.queryByText(NOTICE)).toBeNull();
  });

  it("is not shown while the answer is still loading", () => {
    render(
      <InsightReport
        state={{ question: "q", status: "loading" }}
        onDismiss={() => {}}
      />
    );
    expect(screen.queryByText(NOTICE)).toBeNull();
  });
});

describe("InsightReport with an answer in sections", () => {
  const written = done({
    answer:
      "Our records cover 3 GPs.\n\n### Most works have not started\nMost are **approved**.\n\n" +
      `| Stage | Number |\n|---|---:|\n| Ongoing | 353 |\n\n- One.\n\n(${STAMP})`,
    move: "report",
    answer_format: "sections",
    answer_html: "",
    citations: {},
  });

  it("shows headings, tables and bullets, and no marks", () => {
    const { container } = render(<InsightReport state={written} onDismiss={() => {}} />);
    expect(screen.getByRole("heading", { level: 3 }).textContent).toBe("Most works have not started");
    expect(within(screen.getByRole("table")).getAllByRole("cell").map((c) => c.textContent)).toEqual(["Ongoing", "353"]);
    expect(screen.getAllByRole("listitem").map((x) => x.textContent)).toEqual(["One."]);
    expect(container.textContent).not.toMatch(/###|\*\*|\|/);
    // The stamp stands in the footer, once.
    expect(container.textContent!.split(STAMP)).toHaveLength(2);
  });

  const source = (id: string, says: string) => ({ ...CITATIONS["1-02147"], id, display_sentence: says, url: `/record/${id}` });
  const linked = done({
    ...written.response,
    answer: `### 71% wait\nMost (**71%**) wait, 12 do not.\n\n| Stage | Number |\n|---|---:|\n| Ongoing | 353 |\n\n(${STAMP})`,
    answer_tagged:
      "### [71%](#4-0-0) wait\nMost (**[71%](#4-0-0)**) wait, [12](#9-9-9) do not.\n\n" +
      "| Stage | Number |\n|---|---:|\n| Ongoing | [353](#4-1-0) |",
    citations: { "4-0-0": source("a-1-4-0-0", "Approved: 71%"), "4-1-0": source("a-1-4-1-0", "Ongoing: 353") },
    layout: {
      version: 1, cards: [], warnings: [],
      panels: [{
        kind: "ranked", id: "a-1-4-0-0", ids: ["a-1-4-0-0"], url: "/record/a-1-4-0-0", row: 1, label: "Number of activities",
        by: "stage", scope: "All GPs", total: "100", direction: null, shown: 1, of: 1,
        bars: [{ member: "Approved", fraction: 0.71, share: "71%", value: "71", role: "member" }],
      }],
    },
  });

  it("makes each figure with a source a link to its record, in text, bold, heading and table", () => {
    const { container } = render(<InsightReport state={linked} onDismiss={() => {}} />);
    const links = [...container.querySelectorAll<HTMLAnchorElement>("a[data-finding-id]")];
    expect(links.map((a) => a.textContent)).toEqual(["71%", "71%", "353"]);
    expect(links[2].getAttribute("href")).toMatch(/\/record\/a-1-4-1-0\?format=html$/);
    expect(links[2].target).toBe("_blank");
    expect(container.textContent).toContain("Most (71%) wait, 12 do not."); // no source: plain text
    expect(container.textContent).not.toMatch(/\(#|\*\*/);
    expect(container.textContent).toMatch(/any number to see its source/);
  });

  it("shows the source's own words when a figure is pointed at", () => {
    render(<InsightReport state={linked} onDismiss={() => {}} />);
    fireEvent.mouseEnter(screen.getByRole("link", { name: "353" }));
    expect(screen.getByRole("tooltip").textContent).toContain("Ongoing: 353");
  });

  it("draws a graph under the text that gives its figures, and no cards", () => {
    const { container } = render(<InsightReport state={linked} onDismiss={() => {}} />);
    const prose = container.querySelector('[data-report-part="prose"]')!;
    expect([...prose.children].map((x) => x.getAttribute("data-report-part") ?? x.tagName)).toEqual(["heading", "P", "panels", "table"]);
    expect(container.querySelector('[data-report-part="cards"], [data-report-part="warnings"]')).toBeNull();
  });

  it("leaves an answer without the mark as it was", () => {
    const { container } = render(<InsightReport state={done()} onDismiss={() => {}} />);
    expect(container.querySelector("table, h3")).toBeNull();
  });
});
