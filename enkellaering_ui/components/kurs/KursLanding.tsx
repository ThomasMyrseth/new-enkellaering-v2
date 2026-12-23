"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Markdown } from "@/components/pensum/Markdown";
import { DARK, Feedback, Ring, TAP, muted, useKursSession } from "@/components/kurs/ui";
import { kursApi, kursErrorText, lessonHref } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { KursCatalog } from "@/types/kurs";

type Subject = { id: string; name: string; level: string };

export function KursLanding({ subjects, children }: { subjects: Subject[]; children: React.ReactNode }) {
    const session = useKursSession();
    const [data, setData] = useState<KursCatalog | null>(null);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        if (!session.learner) return;
        kursApi.catalog().then(setData, (e) => setError(kursErrorText(e)));
    }, [session.learner]);

    const progress = (id: string) => (session.learner && data ? (data.subjects.find((s) => s.id === id)?.progress ?? 0) : null);
    const cont = data?.continue;

    return (
        <>
            <section className="grid items-center gap-6 pb-4 pt-2 lg:grid-cols-[minmax(0,1.1fr)_minmax(0,1fr)] lg:gap-10 xl:gap-[72px] xl:pb-[72px] xl:pt-12">
                <div className="flex flex-col gap-4">
                    <h1 className="text-[clamp(32px,4.6vw,48px)] font-semibold leading-[1.05] tracking-tight">
                        Gratis kurs i matematikk – video, flervalg og oppgaver med sjekk
                    </h1>
                    <p className={cn("max-w-[36em] text-lg xl:text-xl", muted)}>
                        Fra 7. trinn til R2. Se en kort video, test deg selv med flervalg, og regn oppgaver der du skriver svaret og får sjekket det med
                        en gang.
                    </p>
                    <div className="flex flex-wrap gap-2 xl:gap-3">
                        {session.learner ? (
                            cont && (
                                <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                                    <Link href={lessonHref(cont.ref)}>Fortsett: {cont.title}</Link>
                                </Button>
                            )
                        ) : (
                            <>
                                <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                                    <Link href="/kurs/registrer">Lag gratis konto</Link>
                                </Button>
                                <Button asChild variant="outline" className={TAP}>
                                    <Link href="/login">Logg inn</Link>
                                </Button>
                            </>
                        )}
                    </div>
                    <p className={cn("text-sm", muted)}>Helt gratis. Ingen kortinfo.</p>
                </div>
                <div
                    aria-label="Eksempel på en oppgave"
                    className="flex flex-col gap-3 rounded-xl border border-stone-200 bg-stone-50 p-5 shadow-[0_12px_32px_-18px_rgba(0,0,0,.35)] dark:border-stone-800 dark:bg-stone-900 xl:gap-4 xl:p-8"
                >
                    <div className="flex flex-wrap justify-between gap-2">
                        <Badge variant="secondary">1T · Andregradslikninger</Badge>
                        <Badge variant="secondary">Oppgave 2a · Middels</Badge>
                    </div>
                    <Markdown className="text-lg">{"Løs likningen $2x^2 + 3x - 2 = 0$."}</Markdown>
                    <div className="flex flex-wrap items-center gap-3 font-semibold">
                        {["0,5", "−2"].map((v) => (
                            <span key={v} className="flex items-center gap-1.5">
                                x =
                                <span className="inline-flex h-11 w-20 items-center rounded-md border border-stone-300 bg-white px-2.5 font-normal dark:border-stone-700 dark:bg-stone-950">
                                    {v}
                                </span>
                            </span>
                        ))}
                    </div>
                    <Feedback kind="ok" title="Riktig!" body="Begge løsningene stemmer. Sammenlign utregningen din med løsningsforslaget." />
                    <div className="flex flex-wrap items-center gap-2 text-sm">
                        <span className={muted}>Hvordan gikk det?</span>
                        {["Fikk det til", "Delvis", "Ikke"].map((r) => (
                            <Badge key={r} variant="secondary">
                                {r}
                            </Badge>
                        ))}
                    </div>
                </div>
            </section>

            {children}

            <section className="flex flex-col gap-3 xl:gap-5">
                <div className="flex flex-wrap items-baseline justify-between gap-2">
                    <h2 className="text-2xl font-semibold">Velg fag</h2>
                    {session.ready && !session.learner && <span className={cn("text-sm", muted)}>Fremgangen din vises her når du er logget inn.</span>}
                </div>
                {error && <p className={cn("text-sm", muted)}>{error}</p>}
                {subjects.length === 0 && <p className={muted}>Kurset er ikke tilgjengelig akkurat nå. Prøv igjen om litt.</p>}
                <div className="grid grid-cols-1 gap-3 min-[401px]:grid-cols-2 md:grid-cols-[repeat(auto-fill,minmax(170px,1fr))] xl:grid-cols-[repeat(auto-fill,minmax(220px,1fr))] xl:gap-5">
                    {subjects.map((s) => (
                        <Link
                            key={s.id}
                            href={`/kurs/${s.id}`}
                            className="flex min-h-[84px] items-center gap-3 rounded-lg border border-stone-200 bg-white p-3.5 text-stone-900 hover:border-yellow-600 hover:bg-yellow-50 dark:border-stone-800 dark:bg-stone-950 dark:text-stone-50 dark:hover:bg-yellow-950/30 xl:min-h-[104px] xl:gap-4 xl:p-5"
                        >
                            <Ring pct={progress(s.id)} />
                            <span className="flex flex-col">
                                <b className="text-[17px]">{s.name}</b>
                                <span className={cn("text-sm", muted)}>{s.level}</span>
                            </span>
                        </Link>
                    ))}
                </div>
            </section>
        </>
    );
}
