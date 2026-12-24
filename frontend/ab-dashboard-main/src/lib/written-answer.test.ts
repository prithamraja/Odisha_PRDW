import { describe, expect, it } from "vitest";

import { parseWrittenAnswer, placeByRow, splitLinks } from "./written-answer";

describe("parseWrittenAnswer", () => {
  it("cuts an answer into its headings, paragraphs, bullets and tables", () => {
    const text = [
      "Our records cover 3 GPs.",
      "",
      "### Most works have not started",
      "Most activities (71%) are approved.",
      "This is one paragraph.",
      "",
      "| Stage | Number |",
      "|---|---:|",
      "| Ongoing | 353 (27%) |",
      "| Abandoned |",
      "",
      "- One.",
      "- Two.",
      "",
      "(as of 2026-09-11)",
    ].join("\n");
    expect(parseWrittenAnswer(text)).toEqual([
      { line: 0, kind: "paragraph", text: "Our records cover 3 GPs." },
      { line: 2, kind: "heading", text: "Most works have not started" },
      { line: 3, kind: "paragraph", text: "Most activities (71%) are approved. This is one paragraph." },
      {
        line: 6,
        kind: "table",
        head: ["Stage", "Number"],
        right: [false, true],
        rows: [["Ongoing", "353 (27%)"], ["Abandoned", ""]],
      },
      { line: 11, kind: "list", ordered: false, start: 1, items: ["One.", "Two."] },
    ]);
  });

  it("keeps a list in one piece over blank lines and carried-on lines", () => {
    expect(parseWrittenAnswer("1. One\n   more\n\n2. Two\n\nAfter.")).toEqual([
      { line: 0, kind: "list", ordered: true, start: 1, items: ["One more", "Two"] },
      { line: 5, kind: "paragraph", text: "After." },
    ]);
  });

  it("starts a bullet list straight under a sentence, and ends a table at the next line", () => {
    expect(parseWrittenAnswer("Two points:\n- A.\n\n| a | b |\n|---|---|\n| 1 | 2 |\nAfter.").map((b) => b.kind)).toEqual([
      "paragraph", "list", "table", "paragraph",
    ]);
  });

  it("leaves an ordinary bracket, a bar and a dash alone", () => {
    const text = "Spending (as planned) | shortfall - both rose\n(half of it)";
    expect(parseWrittenAnswer(text)).toEqual([
      { line: 0, kind: "paragraph", text: "Spending (as planned) | shortfall - both rose (half of it)" },
    ]);
  });
});

describe("splitLinks", () => {
  it("cuts a text at its figures, and leaves other brackets alone", () => {
    expect(splitLinks("Spent [Rs 3.33 crore](#6-0-0), or [56%](#1-0-1) [see note] (a).")).toEqual([
      { text: "Spent " },
      { text: "Rs 3.33 crore", source: "6-0-0" },
      { text: ", or " },
      { text: "56%", source: "1-0-1" },
      { text: " [see note] (a)." },
    ]);
    expect(splitLinks("No figure.")).toEqual([{ text: "No figure." }]);
  });
});

describe("placeByRow", () => {
  const blocks = parseWrittenAnswer("All.\n\n### A\nOne\ncarried on.\n\n- B.\n- C.");
  it("sets a graph under the block that holds its line", () => {
    const [first, second, third] = [{ row: 4 }, { row: 7 }, { row: 3 }];
    expect(placeByRow(blocks, [first, second, third])).toEqual([[], [], [first, third], [second]]);
  });
  it("sets one without a line after the last block", () => {
    expect(placeByRow(blocks, [{}])).toEqual([[], [], [], [{}]]);
    expect(placeByRow([], [{ row: 1 }])).toEqual([]);
  });
});
