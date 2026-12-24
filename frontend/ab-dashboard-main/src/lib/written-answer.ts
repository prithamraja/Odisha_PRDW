/**
 * Parsing for an answer written in sections (`answer_format: "sections"`).
 *
 * The writer of the new flow (`DiscoverChat/picker/writer.py`) sends headings
 * ("### "), paragraphs, bullets, numbered lists and tables. This cuts the text
 * into those blocks and changes no word of it: a line in none of these shapes
 * is a paragraph, so nothing an answer holds is ever dropped.
 *
 * In `answer_tagged` each figure is a link to its source, "[39%](#1-4-2)";
 * `splitLinks` cuts a text at those.
 */

export type WrittenBlock = {
  /** The line of the text that the block starts at, from 0. */
  line: number;
} & (
  | { kind: "heading"; text: string }
  | { kind: "paragraph"; text: string }
  | { kind: "list"; ordered: boolean; start: number; items: string[] }
  | { kind: "table"; head: string[]; right: boolean[]; rows: string[][] }
);

export interface LinkRun {
  text: string;
  /** The figure's source in `citations`; absent for the text between figures. */
  source?: string;
}

const LINK = /\[([^[\]]+)\]\(#(\d+-\d+-\d+)\)/g;

export function splitLinks(text: string): LinkRun[] {
  const runs: LinkRun[] = [];
  let from = 0;
  for (const m of text.matchAll(LINK)) {
    if (m.index > from) runs.push({ text: text.slice(from, m.index) });
    runs.push({ text: m[1], source: m[2] });
    from = m.index + m[0].length;
  }
  if (from < text.length) runs.push({ text: text.slice(from) });
  return runs;
}

/**
 * Each graph under the block that holds its `row`, the line of the text that
 * the service set it under. One without a row comes after the last block.
 */
export function placeByRow<T extends { row?: number }>(blocks: WrittenBlock[], panels: T[]): T[][] {
  const under: T[][] = blocks.map(() => []);
  for (const panel of panels) {
    const row = panel.row ?? Infinity;
    let at = 0;
    while (at + 1 < blocks.length && blocks[at + 1].line <= row) at++;
    under[at]?.push(panel);
  }
  return under;
}

const HEADING = /^#{1,6}\s+(.*?)\s*#*$/;
const BULLET = /^[-*•]\s+(.*)$/;
const NUMBERED = /^(\d+)[.)]\s+(.*)$/;
/** The line under a table's head: dashes, with ":" for the side it is set to. */
const RULE = /^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?$/;
/** The run stamp, as the last line. The page shows it in the footer. */
const STAMP = /\n*^\(as of [^)\n]*\)\s*$/m;

function cells(line: string): string[] {
  return line
    .trim()
    .replace(/^\|/, "")
    .replace(/\|$/, "")
    .split(/(?<!\\)\|/)
    .map((c) => c.trim().replace(/\\\|/g, "|"));
}

export function parseWrittenAnswer(answer: string): WrittenBlock[] {
  const lines = answer.replace(/\r\n/g, "\n").trimEnd().replace(STAMP, "").split("\n");
  const blocks: WrittenBlock[] = [];
  // The block that the next line may carry on; a blank line or another shape ends it.
  let open: WrittenBlock | null = null;
  const add = (block: WrittenBlock) => {
    blocks.push(block);
    open = block;
  };

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line) {
      open = null;
      continue;
    }
    const heading = HEADING.exec(line);
    if (heading) {
      add({ line: i, kind: "heading", text: heading[1] });
      open = null;
      continue;
    }
    const rule = lines[i + 1]?.trim() ?? "";
    if (line.includes("|") && rule.includes("|") && RULE.test(rule)) {
      const head = cells(line);
      const sides = cells(rule);
      const rows: string[][] = [];
      const top = i;
      i += 2;
      for (; i < lines.length && lines[i].includes("|") && lines[i].trim(); i++) {
        const row = cells(lines[i]);
        while (row.length < head.length) row.push("");
        rows.push(row);
      }
      i--; // the line that ended the table is read again, as itself
      add({ line: top, kind: "table", head, right: head.map((_, c) => /^:?-+:$/.test(sides[c] ?? "")), rows });
      open = null;
      continue;
    }
    const bullet = BULLET.exec(line);
    const numbered = NUMBERED.exec(line);
    if (bullet || numbered) {
      const ordered = !bullet;
      const text = bullet ? bullet[1] : numbered![2];
      // A blank line between two items does not end their list.
      const last = open ?? blocks[blocks.length - 1];
      if (last?.kind === "list" && last.ordered === ordered) {
        last.items.push(text);
        open = last;
      } else {
        add({ line: i, kind: "list", ordered, start: ordered ? Number(numbered![1]) : 1, items: [text] });
      }
      continue;
    }
    const current = open as WrittenBlock | null;
    if (current?.kind === "paragraph") current.text += ` ${line}`;
    else if (current?.kind === "list") current.items[current.items.length - 1] += ` ${line}`;
    else add({ line: i, kind: "paragraph", text: line });
  }
  return blocks;
}
