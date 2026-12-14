import ReactMarkdown, { defaultUrlTransform } from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import Link from "next/link";
import "katex/dist/katex.min.css";

import { kbHref } from "@/lib/pensum";
import { cn } from "@/lib/utils";

/** Models sometimes write \( … \) and \[ … \]; KaTeX via remark-math wants $ … $ and $$ … $$. */
export function normalizeMath(md: string): string {
    return md
        .replace(/\\\[([\s\S]+?)\\\]/g, (_, m: string) => `$$${m}$$`)
        .replace(/\\\(([\s\S]+?)\\\)/g, (_, m: string) => `$${m}$`)
        // remark-math renders $$…$$ as display math only when the $$ fences sit on their own lines. Text after an opening
        // fence is dropped as "meta", and a closing $$ after text leaves the block open, which shows as red KaTeX errors.
        // So move both fences onto their own lines, also for blocks over several lines. Keep the opening line's indent,
        // so a block inside a list item stays in that item.
        .replace(/^([ \t]*)\$\$([^$]+?)\$\$[ \t]*$/gm, (_, indent: string, m: string) => `${indent}$$\n${indent}${m.trim()}\n${indent}$$`);
}

/** react-markdown strips unknown URL schemes; keep our own kb: links. */
function urlTransform(url: string): string {
    return url.startsWith("kb:") ? url : defaultUrlTransform(url);
}

export function Markdown({ children, className }: { children: string; className?: string }) {
    return (
        <div
            className={cn(
                "text-[15px] leading-relaxed text-stone-800 dark:text-stone-200 space-y-3 min-w-0",
                "[&_.katex-display]:overflow-x-auto [&_.katex-display]:overflow-y-hidden [&_.katex-display]:py-1",
                className,
            )}
        >
            <ReactMarkdown
                remarkPlugins={[remarkGfm, remarkMath]}
                rehypePlugins={[rehypeKatex]}
                urlTransform={urlTransform}
                components={{
                    p: ({ children }) => <p className="my-0">{children}</p>,
                    ul: ({ children }) => <ul className="list-disc pl-5 space-y-1.5 my-0">{children}</ul>,
                    ol: ({ children }) => <ol className="list-decimal pl-5 space-y-1.5 my-0">{children}</ol>,
                    strong: ({ children }) => <strong className="font-semibold text-stone-950 dark:text-stone-50">{children}</strong>,
                    code: ({ children }) => (
                        <code className="rounded bg-stone-100 dark:bg-stone-800 px-1 py-0.5 text-[0.9em]">{children}</code>
                    ),
                    // Fenced code: one scrollable box; drop the inline-code padding so lines don't show as separate pills.
                    pre: ({ children }) => (
                        <pre className="overflow-x-auto rounded-md border border-stone-200 bg-stone-100 p-3 text-sm leading-snug dark:border-stone-700 dark:bg-stone-800 [&>code]:p-0">
                            {children}
                        </pre>
                    ),
                    table: ({ children }) => (
                        <div className="overflow-x-auto">
                            <table className="text-sm border-collapse [&_td]:border [&_th]:border [&_td]:px-2 [&_th]:px-2 [&_td]:border-stone-200 [&_th]:border-stone-200 dark:[&_td]:border-stone-700 dark:[&_th]:border-stone-700">
                                {children}
                            </table>
                        </div>
                    ),
                    a: ({ href, children }) => {
                        if (href?.startsWith("kb:")) {
                            return (
                                <Link
                                    href={kbHref(href)}
                                    className="font-medium text-amber-800 underline underline-offset-2 hover:text-amber-950 dark:text-amber-300"
                                >
                                    {children}
                                </Link>
                            );
                        }
                        return (
                            <a
                                href={href}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="font-medium text-amber-800 underline underline-offset-2 hover:text-amber-950 dark:text-amber-300"
                            >
                                {children}
                            </a>
                        );
                    },
                }}
            >
                {normalizeMath(children)}
            </ReactMarkdown>
        </div>
    );
}
