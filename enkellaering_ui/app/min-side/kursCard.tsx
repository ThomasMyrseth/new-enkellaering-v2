"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Check } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Bar, Card, muted } from "@/components/kurs/ui";
import { daysAgo, kursApi, readKinds, repeatReason, subjectLabel } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { ChildProgress } from "@/types/kurs";

/** Fills fields an older or different backend left out, so a shape mismatch can't crash the parent's whole page. */
function safeChild(c: ChildProgress): ChildProgress {
    return {
        ...c,
        sessions_7d: c.sessions_7d ?? 0,
        subjects: (Array.isArray(c.subjects) ? c.subjects : []).filter((s) => typeof s === "object" && s !== null && typeof s.id === "string"),
        needs_review: Array.isArray(c.needs_review) ? c.needs_review : [],
    };
}

/** «Kurs – <barn>» per linked child, plus a link to the parent's own course account. Renders nothing otherwise. */
export function KursCard() {
    const [children, setChildren] = useState<ChildProgress[]>([]);
    const [ownLearner, setOwnLearner] = useState(false);

    useEffect(() => {
        setOwnLearner(!!readKinds()?.includes("learner"));
        // The course is an add-on to this page: if the route is missing or fails, show nothing rather than an error to every parent.
        kursApi.children().then((r) => setChildren((r.children ?? []).map(safeChild)), (e) => console.error("GET /kurs/children failed:", e));
    }, []);

    if (!children.length && !ownLearner) return null;
    return (
        <div className="grid w-full gap-4 md:grid-cols-2">
            {children.map((c) => (
                <Card key={c.learner_id}>
                    <div className="flex flex-wrap items-center justify-between gap-2">
                        <h3 className="text-lg font-semibold">Kurs – {c.firstname_student}</h3>
                        <Badge variant="secondary" className="gap-1 font-normal text-green-800 dark:text-green-300">
                            <Check className="size-3.5" aria-hidden /> Koblet
                        </Badge>
                    </div>
                    <p className={cn("text-sm", muted)}>
                        {c.last_active_at ? `Sist aktiv ${daysAgo(c.last_active_at)}` : "Ikke aktiv ennå"} · {c.sessions_7d} økter siste 7 dager
                    </p>
                    {c.subjects.map((s) => (
                        <div key={s.id} className="flex flex-col gap-1.5">
                            <div className="flex justify-between text-sm">
                                <span>{subjectLabel(s.id)}</span>
                                <b>{s.progress} %</b>
                            </div>
                            <Bar pct={s.progress} label={`${subjectLabel(s.id)} ${s.progress} prosent`} />
                        </div>
                    ))}
                    {c.needs_review.length > 0 && (
                        <div className="text-sm">
                            <b>Trenger repetisjon</b>
                            <br />
                            {c.needs_review.map((r) => `${r.title} (${repeatReason(r)})`).join(", ")}
                        </div>
                    )}
                </Card>
            ))}
            {ownLearner && (
                <Card>
                    <h3 className="text-lg font-semibold">Kurs</h3>
                    <p className={cn("text-sm", muted)}>Du har også en kurskonto med video, flervalg og oppgaver.</p>
                    <Link href="/kurs/min-side" className="inline-flex min-h-11 items-center self-start text-sm text-amber-800 underline underline-offset-2 dark:text-amber-300">
                        Til kurset ditt
                    </Link>
                </Card>
            )}
        </div>
    );
}
