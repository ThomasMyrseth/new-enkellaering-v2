"use client";

import Link from "next/link";
import { useState } from "react";
import { toast } from "sonner";
import { ChevronDown, FileText, Link2, MessageSquarePlus } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from "@/components/ui/collapsible";
import { Markdown } from "@/components/pensum/Markdown";
import { absoluteUrl, kbHref, pensumApi } from "@/lib/pensum";
import type { ExamSource, TaskPart, TaskSummary } from "@/types/pensum";

const LEVEL_STYLE: Record<string, string> = {
    lett: "bg-green-100 text-green-800 border-green-200 dark:bg-green-950 dark:text-green-200",
    middels: "bg-amber-100 text-amber-900 border-amber-200 dark:bg-amber-950 dark:text-amber-200",
    vanskelig: "bg-rose-100 text-rose-800 border-rose-200 dark:bg-rose-950 dark:text-rose-200",
};
const LEVEL_LABEL: Record<string, string> = { lett: "Lett", middels: "Middels", vanskelig: "Vanskelig" };

export function PartBadge({ source }: { source: ExamSource }) {
    const part = source.part === "1" ? "Del 1 · uten hjelpemidler" : "Del 2 · med hjelpemidler";
    const style =
        source.part === "1"
            ? "bg-sky-100 text-sky-900 border-sky-200 dark:bg-sky-950 dark:text-sky-200"
            : "bg-violet-100 text-violet-900 border-violet-200 dark:bg-violet-950 dark:text-violet-200";
    return (
        <Badge variant="outline" className={style}>
            {part}
        </Badge>
    );
}

export function LevelBadge({ level }: { level: string }) {
    return (
        <Badge variant="outline" className={LEVEL_STYLE[level] ?? ""}>
            {LEVEL_LABEL[level] ?? level}
        </Badge>
    );
}

export function sourceLine(source: ExamSource): string {
    return `${source.exam} · Del ${source.part} · Oppgave ${source.task}`;
}

export async function copyLink(path: string, label = "Lenke kopiert") {
    try {
        await navigator.clipboard.writeText(absoluteUrl(path));
        toast.success(label);
    } catch {
        toast.error("Kunne ikke kopiere lenken");
    }
}

export function SourceBox({ source }: { source: ExamSource }) {
    return (
        <div className="flex flex-col gap-1.5 rounded-lg border border-stone-200 bg-stone-50 p-3 text-sm dark:border-stone-800 dark:bg-stone-900">
            <span className="text-xs font-semibold uppercase tracking-wide text-stone-600 dark:text-stone-400">Bygger på</span>
            <span className="font-semibold text-stone-900 dark:text-stone-100">
                {source.exam} ({source.date}) · Del {source.part} · Oppgave {source.task}
                {source.points ? ` · ${source.points} poeng` : ""}
            </span>
            <span className="text-stone-700 dark:text-stone-300">
                Oppgaven er skrevet om med nye tall. Originalen står på side {source.pdf_page} i oppgavesettet.
            </span>
            <span className="flex flex-wrap gap-x-4 gap-y-1 font-medium">
                <a className="inline-flex items-center text-amber-800 underline underline-offset-2 dark:text-amber-300 max-lg:min-h-10" href={source.pdf_url} target="_blank" rel="noopener noreferrer">
                    Original oppgave (PDF)
                </a>
                <a className="inline-flex items-center text-amber-800 underline underline-offset-2 dark:text-amber-300 max-lg:min-h-10" href={source.solution_url} target="_blank" rel="noopener noreferrer">
                    Løsningsforslag
                </a>
            </span>
        </div>
    );
}

/** One task part with "Vis hint" / "Vis løsning". */
export function PartView({ part, showLabel }: { part: TaskPart; showLabel: boolean }) {
    return (
        <div className="flex flex-col gap-3 rounded-lg border border-stone-200 p-4 dark:border-stone-800">
            <div className="flex gap-3 items-start min-w-0">
                {showLabel && <span className="text-lg font-bold shrink-0">{part.label}</span>}
                <Markdown className="text-base">{part.prompt_md}</Markdown>
            </div>
            <div className="flex flex-col gap-2">
                <Reveal label="hint">
                    <div className="rounded-md bg-stone-100 p-3 dark:bg-stone-800">
                        <Markdown>{part.hint_md}</Markdown>
                    </div>
                </Reveal>
                <Reveal label="løsning">
                    <div className="rounded-md bg-yellow-50 p-3 dark:bg-yellow-950/40">
                        <Markdown>{part.solution_md}</Markdown>
                    </div>
                </Reveal>
            </div>
        </div>
    );
}

function Reveal({ label, children }: { label: string; children: React.ReactNode }) {
    const [open, setOpen] = useState(false);
    return (
        <Collapsible open={open} onOpenChange={setOpen}>
            <CollapsibleTrigger asChild>
                <Button variant="outline" size="sm" className="max-lg:h-10" aria-expanded={open}>
                    {open ? `Skjul ${label}` : `Vis ${label}`}
                    <ChevronDown className={open ? "rotate-180 transition-transform" : "transition-transform"} />
                </Button>
            </CollapsibleTrigger>
            <CollapsibleContent className="pt-2">{children}</CollapsibleContent>
        </Collapsible>
    );
}

/** Card for a task in a chapter or topic overview. Practice tasks can show their solution inline. */
export function TaskCard({ task, onSendToChat }: { task: TaskSummary; onSendToChat?: (task: TaskSummary) => void }) {
    const href = kbHref(task.ref);
    const [parts, setParts] = useState<TaskPart[] | null>(null);
    const [open, setOpen] = useState(false);
    const [loading, setLoading] = useState(false);

    const toggleSolution = async () => {
        if (!open && !parts) {
            setLoading(true);
            try {
                setParts((await pensumApi.task(task.ref)).task.parts);
            } catch {
                toast.error("Kunne ikke hente løsningen");
                setLoading(false);
                return;
            }
            setLoading(false);
        }
        setOpen(!open);
    };

    return (
        <div className="flex flex-col gap-3 rounded-lg border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-950">
            <div className="flex flex-wrap items-center gap-2">
                {task.source ? <PartBadge source={task.source} /> : task.level ? <LevelBadge level={task.level} /> : null}
                {task.source?.points && <span className="text-xs text-stone-600 dark:text-stone-400">{task.source.points} poeng</span>}
            </div>
            <span className="font-semibold text-stone-950 dark:text-stone-50">{task.title}</span>
            <Markdown className="text-stone-700 dark:text-stone-300">{task.preview_md}</Markdown>
            {task.source && (
                <div className="flex flex-wrap items-center gap-2 rounded-md bg-stone-50 px-3 py-2 text-sm text-stone-700 dark:bg-stone-900 dark:text-stone-300">
                    <span className="flex min-w-0 flex-1 basis-48 items-start gap-2">
                        <FileText className="mt-0.5 h-4 w-4 shrink-0" aria-hidden />
                        <span>
                            Bygger på <strong className="font-semibold">{sourceLine(task.source)}</strong>
                        </span>
                    </span>
                    <a
                        className="ml-auto inline-flex items-center text-amber-800 underline underline-offset-2 dark:text-amber-300 max-lg:min-h-10"
                        href={task.source.pdf_url}
                        target="_blank"
                        rel="noopener noreferrer"
                    >
                        Original (PDF)
                    </a>
                </div>
            )}
            <div className="flex flex-wrap gap-2">
                <Button asChild variant="secondary" size="sm" className="bg-yellow-400 text-yellow-950 hover:bg-yellow-300 max-lg:h-10">
                    <Link href={href}>Åpne oppgave</Link>
                </Button>
                {task.kind === "oving" && (
                    <Button variant="outline" size="sm" className="max-lg:h-10" onClick={toggleSolution} disabled={loading} aria-expanded={open}>
                        {loading ? "Henter …" : open ? "Skjul løsning" : "Vis løsning"}
                    </Button>
                )}
                <Button variant="outline" size="sm" className="max-lg:h-10" onClick={() => copyLink(href)}>
                    <Link2 /> Del lenke
                </Button>
                {onSendToChat && (
                    <Button variant="outline" size="sm" className="max-lg:h-10" onClick={() => onSendToChat(task)}>
                        <MessageSquarePlus /> Send til chat
                    </Button>
                )}
            </div>
            {open && parts && (
                <div className="flex flex-col gap-2 rounded-md bg-yellow-50 p-3 dark:bg-yellow-950/40">
                    {parts.map((p) => (
                        <div key={p.label} className="flex gap-2 min-w-0">
                            {parts.length > 1 && <span className="font-bold shrink-0">{p.label}</span>}
                            <Markdown>{p.solution_md}</Markdown>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
