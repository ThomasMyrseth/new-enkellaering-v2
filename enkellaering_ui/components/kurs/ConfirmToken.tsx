"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { Button } from "@/components/ui/button";
import { Field } from "@/components/kurs/SignupForm";
import { Card, DARK, ErrorCard, Feedback, TAP, muted } from "@/components/kurs/ui";
import { ApiError } from "@/lib/api";
import { kursApi } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { TokenAction, TokenInfo, TokenPurpose, TokenResult } from "@/types/kurs";

/** What each email link does. GET only shows this; the buttons POST (mail scanners follow GET links). */
const TEXT: Record<TokenPurpose, (n: string) => { title: string; body: string }> = {
    parent_consent: (n) => ({
        title: `Bekreft kontoen til ${n}`,
        body: `${n} har laget en gratis konto i Enkel Læring Kurs. Elever under 14 år trenger samtykke fra en foresatt for at fremgangen skal lagres. Når du bekrefter, blir kontoen aktiv. Er du kunde hos Enkel Læring med denne e-posten, kobles kontoen også til Min side.`,
    }),
    parent_link: (n) => ({
        title: `Koble ${n} til Min side`,
        body: `Når du bekrefter, ser du fremgangen til ${n} i kurset på Min side. Lærerne dere har hos Enkel Læring ser den også.`,
    }),
    parent_info: (n) => ({
        title: `${n} har laget en konto i Enkel Læring Kurs`,
        body: `Du er oppgitt som foresatt til ${n}. Bekreft at det stemmer. Er det ikke deg, fjerner vi opplysningene dine fra kontoen.`,
    }),
};

function doneText({ purpose, result }: TokenResult): string {
    if (result === "deleted") return "Kontoen er slettet.";
    if (result === "declined") return "Greit. Opplysningene dine er fjernet fra kontoen.";
    if (purpose === "parent_consent") return "Takk! Kontoen er bekreftet, og fremgangen lagres nå.";
    if (purpose === "parent_link") return "Takk! Kontoen er koblet. Du ser fremgangen på Min side.";
    return "Takk for at du bekreftet.";
}

export function ConfirmToken({ token }: { token: string }) {
    const [info, setInfo] = useState<TokenInfo | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [busy, setBusy] = useState(false);
    const [done, setDone] = useState<TokenResult | null>(null);
    const [child, setChild] = useState("");

    useEffect(() => {
        kursApi.tokenInfo(token).then(setInfo, (e) =>
            setError(e instanceof ApiError && e.status === 404 ? "Lenken er ugyldig eller utløpt." : "Noe gikk galt. Prøv igjen om litt."),
        );
    }, [token]);

    async function act(action: TokenAction) {
        setBusy(true);
        setError(null);
        try {
            setDone(await kursApi.useToken(token, action, action === "confirm" && info?.purpose === "parent_link" ? child.trim() : undefined));
        } catch (e) {
            setError(e instanceof ApiError && e.status < 500 ? e.message || "Lenken kunne ikke brukes." : "Noe gikk galt. Prøv igjen om litt.");
        } finally {
            setBusy(false);
        }
    }

    const heading = <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Bekreft konto</h1>;
    if (done) {
        return (
            <div className="flex flex-col gap-4">
                {heading}
                <Feedback kind="ok" title="Ferdig" body={doneText(done)} />
                {done.purpose === "parent_link" && done.result === "confirmed" && (
                    <div>
                        <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                            <Link href="/login">Logg inn på Min side</Link>
                        </Button>
                    </div>
                )}
            </div>
        );
    }
    if (error && !info) return <>{heading}<ErrorCard text={error} /></>;
    if (!info) return <p className={muted}>Henter …</p>;
    if (!info.valid) return <>{heading}<ErrorCard text="Lenken er allerede brukt eller har utløpt." /></>;

    const t = TEXT[info.purpose](info.first_name ?? "");
    return (
        <div className="flex flex-col gap-4 xl:gap-5">
            <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">{t.title}</h1>
            <Card>
                <p>{t.body}</p>
                {info.purpose === "parent_link" && (
                    <Field
                        id="bk-child"
                        label="Har du flere barn hos Enkel Læring? Skriv fornavnet barnet har hos oss"
                        optional
                        value={child}
                        onChange={(e) => setChild(e.target.value)}
                    />
                )}
            </Card>
            {error && <Feedback kind="bad" title="Det gikk ikke" body={error} />}
            <div className="flex flex-wrap gap-2">
                <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={() => act("confirm")} disabled={busy}>
                    Bekreft
                </Button>
                <Button variant="outline" className={TAP} onClick={() => act("decline")} disabled={busy}>
                    Ikke meg / slett
                </Button>
            </div>
        </div>
    );
}
