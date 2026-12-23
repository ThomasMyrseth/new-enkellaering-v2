"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Check, CircleHelp, Lock, X } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Markdown } from "@/components/pensum/Markdown";
import { KURS_SESSION_EVENT, kursToken } from "@/lib/kurs";
import { cn } from "@/lib/utils";

// Button colours. Passed with variant="secondary"; the dark: classes beat the variant's dark:bg-stone-* (see TODO.md).
export const YELLOW = "bg-yellow-400 text-yellow-950 hover:bg-yellow-300 dark:bg-yellow-400 dark:text-yellow-950 dark:hover:bg-yellow-300";
export const DARK = "bg-stone-900 text-stone-50 hover:bg-stone-800 dark:bg-stone-50 dark:text-stone-900 dark:hover:bg-stone-200";
export const TAP = "h-11 px-5";

/** Page frame: slate page, wide content column (up to 1680 px), roomy padding on big screens. */
export function KursShell({ children, narrow = false }: { children: React.ReactNode; narrow?: boolean }) {
    return (
        <main className="min-h-screen w-full min-w-0 bg-slate-200 dark:bg-slate-900">
            <div className="flex flex-col">
                <KursTopBar />
                <div
                    className={cn(
                        "mx-auto flex w-full flex-col gap-4 px-4 pb-12 pt-4 sm:px-6 xl:gap-6 xl:px-[clamp(32px,5vw,96px)] xl:pb-[72px] xl:pt-10",
                        narrow ? "max-w-[760px] xl:max-w-[840px]" : "max-w-[1680px]",
                    )}
                >
                    {children}
                </div>
            </div>
        </main>
    );
}

function KursTopBar() {
    const [state, setState] = useState<"unknown" | "learner" | "out">("unknown");
    useEffect(() => onSessionChange(() => setState(kursToken() ? "learner" : "out")), []);
    return (
        <div className="flex min-h-14 items-center gap-3 border-b border-stone-300 bg-white/70 px-4 py-2 dark:border-stone-800 dark:bg-stone-950/70 sm:px-6 xl:px-[clamp(32px,5vw,96px)]">
            <Link href="/kurs" className="inline-flex min-h-11 items-center whitespace-nowrap font-semibold text-stone-900 dark:text-stone-50">
                Enkel Læring Kurs
            </Link>
            <span className="flex-1" />
            {state === "learner" && (
                <Button asChild variant="outline" size="sm" className="h-11">
                    <Link href="/kurs/min-side">Min side</Link>
                </Button>
            )}
            {state === "out" && (
                <>
                    <Button asChild variant="ghost" size="sm" className="h-11">
                        <Link href="/login">Logg inn</Link>
                    </Button>
                    <Button asChild variant="secondary" size="sm" className={cn("h-11 rounded-full", DARK)}>
                        <Link href="/kurs/registrer">
                            <span className="max-sm:hidden">Lag gratis konto</span>
                            <span className="sm:hidden">Ny konto</span>
                        </Link>
                    </Button>
                </>
            )}
        </div>
    );
}

export function Card({ children, className }: { children: React.ReactNode; className?: string }) {
    return (
        <div className={cn("flex flex-col gap-3 rounded-lg border border-stone-200 bg-white p-4 dark:border-stone-800 dark:bg-stone-950 sm:p-5 xl:gap-5 xl:rounded-xl xl:p-6", className)}>
            {children}
        </div>
    );
}

export function Crumbs({ items }: { items: { label: string; href?: string }[] }) {
    return (
        <nav aria-label="Brødsmuler" className="flex flex-wrap items-center gap-1.5 text-sm text-stone-600 dark:text-stone-400">
            {items.map((c, i) => (
                <span key={`${c.label}-${i}`} className="flex items-center gap-1.5">
                    {i > 0 && <span aria-hidden>/</span>}
                    {c.href ? (
                        <Link href={c.href} className="inline-flex min-h-6 min-w-6 items-center justify-center underline underline-offset-2 max-lg:min-h-11">
                            {c.label}
                        </Link>
                    ) : (
                        <span aria-current="page" className="text-stone-900 dark:text-stone-100">
                            {c.label}
                        </span>
                    )}
                </span>
            ))}
        </nav>
    );
}

/** Progress ring. `pct` null: not logged in or not started. */
export function Ring({ pct }: { pct: number | null }) {
    const c = 2 * Math.PI * 22;
    const v = pct ?? 0;
    return (
        <svg viewBox="0 0 52 52" className="size-[52px] shrink-0" role="img" aria-label={pct === null ? "Ikke startet" : `Fremgang ${pct} prosent`}>
            <circle cx="26" cy="26" r="22" fill="none" strokeWidth="6" className="stroke-stone-200 dark:stroke-stone-800" />
            {v > 0 && (
                <circle
                    cx="26" cy="26" r="22" fill="none" strokeWidth="6" strokeLinecap="round" className="stroke-yellow-600"
                    strokeDasharray={`${((c * v) / 100).toFixed(1)} ${c.toFixed(1)}`} transform="rotate(-90 26 26)"
                />
            )}
            <text x="26" y="30" textAnchor="middle" className="fill-stone-900 text-[13px] font-semibold dark:fill-stone-50">
                {pct === null ? "–" : `${v}%`}
            </text>
        </svg>
    );
}

export function Bar({ pct, label }: { pct: number; label: string }) {
    return (
        <div className="h-2 w-full overflow-hidden rounded-full bg-stone-200 dark:bg-stone-800" role="img" aria-label={label}>
            <div className="h-full rounded-full bg-yellow-600" style={{ width: `${pct}%` }} />
        </div>
    );
}

export function Dots({ pct }: { pct: number }) {
    const n = Math.round(pct / 20);
    return (
        <span className="inline-flex shrink-0 gap-1 align-middle" role="img" aria-label={`Mestring ${pct} prosent`}>
            {[0, 1, 2, 3, 4].map((i) => (
                <i key={i} className={cn("size-2.5 rounded-full border-2 border-yellow-600", i < n && "bg-yellow-600")} />
            ))}
        </span>
    );
}

export type FeedbackKind = "ok" | "bad" | "unk";
const FB: Record<FeedbackKind, string> = {
    ok: "border-green-300 bg-green-50 text-green-800 dark:border-green-800 dark:bg-green-950 dark:text-green-300",
    bad: "border-red-300 bg-red-50 text-red-700 dark:border-red-900 dark:bg-red-950 dark:text-red-300",
    unk: "border-yellow-300 bg-yellow-50 text-amber-800 dark:border-yellow-900 dark:bg-yellow-950/50 dark:text-yellow-300",
};

// The backend's short feedback ("Riktig!") often repeats the title; don't show it twice.
const norm = (t: string) => t.trim().replace(/[.!]+$/, "").toLowerCase();

export function Feedback({ kind, title, body, children }: { kind: FeedbackKind; title: string; body?: string; children?: React.ReactNode }) {
    const Icon = kind === "ok" ? Check : kind === "bad" ? X : CircleHelp;
    return (
        <div role="status" className={cn("flex items-start gap-2.5 rounded-lg border px-3.5 py-3 xl:px-4 xl:py-4", FB[kind])}>
            <Icon className="mt-0.5 size-[18px] shrink-0" aria-hidden />
            <div className="flex min-w-0 flex-1 flex-col gap-1">
                <strong className="font-semibold">{title}</strong>
                {body && norm(body) !== norm(title) && <Markdown className="text-stone-800 dark:text-stone-200">{body}</Markdown>}
                {children}
            </div>
        </div>
    );
}

/** Signed-out (or not a learner): the practice needs a free account. */
export function Gate({ what }: { what: string }) {
    return (
        <Card className="items-start bg-stone-50 dark:bg-stone-900">
            <Lock className="size-5" aria-hidden />
            <h3 className="text-lg font-semibold">Lag gratis konto for å {what}</h3>
            <p className="text-stone-600 dark:text-stone-400">Kontoen er gratis. Vi lagrer fremgangen din, så du kan fortsette der du slapp.</p>
            <div className="flex flex-wrap gap-2">
                <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                    <Link href="/kurs/registrer">Lag gratis konto</Link>
                </Button>
                <Button asChild variant="outline" className={TAP}>
                    <Link href="/login">Logg inn</Link>
                </Button>
            </div>
        </Card>
    );
}

/** A /kurs call failed: show why, with a retry. */
export function ErrorCard({ text, onRetry }: { text: string; onRetry?: () => void }) {
    return (
        <Card className="items-start bg-stone-50 dark:bg-stone-900">
            <p className="text-stone-700 dark:text-stone-300">{text}</p>
            {onRetry && (
                <Button variant="outline" className={TAP} onClick={onRetry}>
                    Prøv igjen
                </Button>
            )}
        </Card>
    );
}


/** `ready` is false on the server and the first client render, so pages don't flash the wrong state. */
export function useKursSession() {
    const [s, set] = useState({ ready: false, learner: false, loggedIn: false });
    useEffect(() => onSessionChange(() => set({ ready: true, learner: !!kursToken(), loggedIn: localStorage.getItem("isAuthenticated") === "true" })), []);
    return s;
}

/** Runs `read` now and on every login/logout (this tab or another). Returns the cleanup. */
function onSessionChange(read: () => void) {
    read();
    window.addEventListener(KURS_SESSION_EVENT, read);
    window.addEventListener("storage", read);
    return () => {
        window.removeEventListener(KURS_SESSION_EVENT, read);
        window.removeEventListener("storage", read);
    };
}

export const muted = "text-stone-600 dark:text-stone-400";
