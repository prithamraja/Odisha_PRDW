import { createContext, Fragment, useContext, useMemo } from "react";

import { splitBold } from "@/lib/insights-report";
import { parseWrittenAnswer, placeByRow, splitLinks, type WrittenBlock } from "@/lib/written-answer";
import type { DiscoverCitation, LayoutPanel } from "@/services/discover-api";
import { SourceLink } from "./CitationSpan";
import { ReportPanelGroup } from "./ReportPanel";

type Citations = Record<string, DiscoverCitation>;
const Sources = createContext<Citations>({});

/**
 * An answer in sections: headings, paragraphs, bullets and tables, in the
 * report card's own type and colours, with each figure a link to its source
 * and each graph under the text that gives its figures. The words are the
 * service's, untouched.
 */
export function WrittenAnswer({
  answer,
  citations = {},
  panels = [],
}: {
  answer: string;
  citations?: Citations;
  panels?: LayoutPanel[];
}) {
  const blocks = useMemo(() => parseWrittenAnswer(answer), [answer]);
  const under = placeByRow(blocks, panels);
  return (
    <Sources.Provider value={citations}>
      <div className="space-y-4" data-report-part="prose">
        {blocks.map((block, i) => (
          <Fragment key={i}>
            <Block block={block} />
            <ReportPanelGroup panels={under[i]} />
          </Fragment>
        ))}
      </div>
    </Sources.Provider>
  );
}

/** Text with its emphasis and its links. A figure without a source is text. */
function Text({ text }: { text: string }) {
  const citations = useContext(Sources);
  return (
    <>
      {splitBold(text).map((run, i) => {
        const parts = splitLinks(run.text).map((part, j) => {
          const citation = part.source ? citations[part.source] : undefined;
          return citation ? (
            <SourceLink key={j} citation={citation}>
              {part.text}
            </SourceLink>
          ) : (
            <Fragment key={j}>{part.text}</Fragment>
          );
        });
        return run.bold ? (
          <strong key={i} className="font-semibold text-ink">
            {parts}
          </strong>
        ) : (
          <Fragment key={i}>{parts}</Fragment>
        );
      })}
    </>
  );
}

const BODY = "text-[14px] leading-relaxed text-report-ink-soft";

function Block({ block }: { block: WrittenBlock }) {
  switch (block.kind) {
    case "heading":
      return (
        <h3
          data-report-part="heading"
          className="pt-4 font-display text-[17px] leading-snug text-report-cyan-deep"
        >
          <Text text={block.text} />
        </h3>
      );
    case "list": {
      const List = block.ordered ? "ol" : "ul";
      return (
        <List
          start={block.ordered ? block.start : undefined}
          className={`${BODY} pl-5 space-y-1.5 marker:text-report-ink-muted ${
            block.ordered ? "list-decimal" : "list-disc"
          }`}
        >
          {block.items.map((item, i) => (
            <li key={i}>
              <Text text={item} />
            </li>
          ))}
        </List>
      );
    }
    case "table":
      return (
        <div data-report-part="table" className="overflow-x-auto rounded-[10px] border border-report-line">
          <table className="w-full border-collapse text-[13px] leading-snug text-report-ink-soft">
            <thead>
              <tr className="bg-report-cyan-wash">
                {block.head.map((cell, c) => (
                  <th
                    key={c}
                    scope="col"
                    className={`px-3.5 py-2 font-semibold text-report-ink ${block.right[c] ? "text-right" : "text-left"}`}
                  >
                    <Text text={cell} />
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {block.rows.map((row, r) => (
                <tr key={r} className="border-t border-report-line">
                  {row.map((cell, c) => (
                    <td
                      key={c}
                      className={`px-3.5 py-2 align-top ${block.right[c] ? "text-right tabular-nums" : "text-left"}`}
                    >
                      <Text text={cell} />
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
    default:
      return (
        <p className={BODY}>
          <Text text={block.text} />
        </p>
      );
  }
}
