"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { FirebaseError } from "firebase/app";
import { createUserWithEmailAndPassword, signInWithEmailAndPassword } from "firebase/auth";
import { Check } from "lucide-react";

import { auth } from "@/app/auth/firebase";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Card, DARK, Feedback, TAP, muted } from "@/components/kurs/ui";
import { CONSENT_TEXT, CONSENT_TEXT_VERSION, SCHOOL_YEARS, kursApi, postLogin, returnPath, storeLogin } from "@/lib/kurs";
import { ApiError } from "@/lib/api";
import { cn } from "@/lib/utils";
import type { LearnerStatus } from "@/types/kurs";

const YEAR = new Date().getFullYear();
const EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

/** "+47 412 34 567" -> "41234567"; "" -> null; anything else -> undefined (invalid). */
export function normalizePhone(raw: string): string | null | undefined {
    const s = raw.replace(/[\s-]/g, "").replace(/^(\+47|0047)/, "");
    if (!s) return null;
    return /^\d{8}$/.test(s) ? s : undefined;
}

type Errors = Record<string, string>;

export function Field({
    id, label, error, optional, ...input
}: { id: string; label: string; error?: string; optional?: boolean } & React.InputHTMLAttributes<HTMLInputElement>) {
    return (
        <div className="flex flex-col gap-1.5">
            <Label htmlFor={id} className="font-semibold">
                {label}
                {optional && <span className={cn("font-normal", muted)}> (valgfritt)</span>}
            </Label>
            <Input
                id={id}
                className={cn("h-11 text-base", error && "border-red-600 dark:border-red-400")}
                aria-invalid={error ? true : undefined}
                aria-describedby={error ? `${id}-err` : undefined}
                {...input}
            />
            {error && (
                <span id={`${id}-err`} className="text-sm text-red-700 dark:text-red-400">
                    {error}
                </span>
            )}
        </div>
    );
}

export function SubjectChips({
    subjects, value, onChange, error,
}: { subjects: { id: string; name: string }[]; value: string[]; onChange: (v: string[]) => void; error?: string }) {
    return (
        <fieldset className="flex flex-col gap-2">
            <legend className="mb-2 text-sm font-semibold">Fag du vil øve på</legend>
            <div className="flex flex-wrap gap-2" aria-describedby={error ? "subj-err" : undefined}>
                {subjects.map((s) => {
                    const on = value.includes(s.id);
                    return (
                        <button
                            key={s.id}
                            type="button"
                            aria-pressed={on}
                            onClick={() => onChange(on ? value.filter((v) => v !== s.id) : [...value, s.id])}
                            className={cn(
                                "inline-flex min-h-11 items-center gap-1.5 rounded-full border px-3 text-sm",
                                on
                                    ? "border-yellow-600 bg-yellow-200 text-stone-900 dark:bg-yellow-900/60 dark:text-stone-50"
                                    : "border-stone-300 bg-white dark:border-stone-700 dark:bg-stone-950",
                            )}
                        >
                            {on && <Check className="size-4" aria-hidden />}
                            {s.name}
                        </button>
                    );
                })}
            </div>
            {error && (
                <span id="subj-err" tabIndex={-1} className="text-sm text-red-700 dark:text-red-400">
                    {error}
                </span>
            )}
        </fieldset>
    );
}

export function SchoolYearSelect({ value, onChange, error }: { value: string; onChange: (v: string) => void; error?: string }) {
    return (
        <div className="flex flex-col gap-1.5">
            <Label htmlFor="su-year" className="font-semibold">
                Skoletrinn
            </Label>
            <Select value={value} onValueChange={onChange}>
                <SelectTrigger id="su-year" className={cn("h-11 text-base", error && "border-red-600")} aria-invalid={error ? true : undefined} aria-describedby={error ? "su-year-err" : undefined}>
                    <SelectValue placeholder="Velg …" />
                </SelectTrigger>
                <SelectContent>
                    {SCHOOL_YEARS.map((y) => (
                        <SelectItem key={y} value={y}>
                            {y}
                        </SelectItem>
                    ))}
                </SelectContent>
            </Select>
            {error && <span id="su-year-err" className="text-sm text-red-700 dark:text-red-400">{error}</span>}
        </div>
    );
}

const EMPTY = {
    first: "", last: "", email: "", pw: "", phone: "", birth: "", year: "", subj: [] as string[],
    self: false, pfirst: "", plast: "", pemail: "", pphone: "", consent: false,
};

export function SignupForm({ subjects }: { subjects: { id: string; name: string }[] }) {
    const [f, setF] = useState(EMPTY);
    // Set after mount: the server render has no URL, so reading it during render would break hydration.
    const [loginHref, setLoginHref] = useState("/login");
    useEffect(() => {
        const back = returnPath();
        if (back) setLoginHref(`/login?neste=${encodeURIComponent(back)}`);
    }, []);
    const [step, setStepRaw] = useState(1);
    // An error from the last submit no longer applies once the user goes back to edit.
    const setStep = (n: number) => { setSubmitError(null); setStepRaw(n); };
    const [err, setErr] = useState<Errors>({});
    const [busy, setBusy] = useState(false);
    const [submitError, setSubmitError] = useState<string | null>(null);
    const [done, setDone] = useState<LearnerStatus | null>(null);

    const set = <K extends keyof typeof EMPTY>(k: K, v: (typeof EMPTY)[K]) => setF((o) => ({ ...o, [k]: v }));
    const birth = Number(f.birth);
    const age = f.birth ? YEAR - birth : null;
    const canSelf = age !== null && birth <= YEAR - 18;
    const needsConsent = age !== null && birth > YEAR - 14; // self-consent from the year you turn 14 (spec revisions)
    const name = (id: string) => subjects.find((s) => s.id === id)?.name ?? id;

    function validate(s: number): boolean {
        const e: Errors = {};
        if (s === 1) {
            if (!f.first.trim()) e.first = "Skriv fornavnet ditt.";
            if (!f.last.trim()) e.last = "Skriv etternavnet ditt.";
            if (!EMAIL.test(f.email.trim())) e.email = "Skriv en gyldig e-postadresse.";
            if (f.pw.length < 8) e.pw = "Passordet må ha minst 8 tegn.";
            if (normalizePhone(f.phone) === undefined) e.phone = "Skriv et norsk mobilnummer med 8 siffer.";
            if (!(birth >= 1940 && birth <= YEAR - 6)) e.birth = "Skriv fødselsåret med fire sifre.";
            if (!f.year) e.year = "Velg skoletrinn.";
            if (!f.subj.length) e.subj = "Velg minst ett fag.";
        }
        if (s === 2 && !f.self) {
            if (!f.pfirst.trim()) e.pfirst = "Skriv fornavnet til en foresatt.";
            if (!f.plast.trim()) e.plast = "Skriv etternavnet til en foresatt.";
            if (!EMAIL.test(f.pemail.trim())) e.pemail = "Skriv en gyldig e-postadresse.";
            else if (f.pemail.trim().toLowerCase() === f.email.trim().toLowerCase()) e.pemail = "Foresatt må ha en annen e-post enn eleven.";
            if (normalizePhone(f.pphone) === undefined) e.pphone = "Skriv et norsk mobilnummer med 8 siffer.";
        }
        setErr(e);
        const first = Object.keys(e)[0];
        if (first) setTimeout(() => document.getElementById(first === "subj" ? "subj-err" : first === "year" ? "su-year" : `su-${first}`)?.focus());
        return !first;
    }

    const next = () => {
        if (!validate(step)) return;
        if (step === 1 && !canSelf && f.self) set("self", false);
        setStep(step + 1);
        window.scrollTo({ top: 0 });
    };

    async function create() {
        if (!f.consent || busy) return;
        setBusy(true);
        setSubmitError(null);
        const email = f.email.trim();
        try {
            let cred;
            try {
                cred = await createUserWithEmailAndPassword(auth, email, f.pw);
            } catch (e) {
                // Same Firebase account as a tutoring parent (or an earlier signup that stopped half-way): sign in instead.
                if (!(e instanceof FirebaseError && e.code === "auth/email-already-in-use")) throw e;
                cred = await signInWithEmailAndPassword(auth, email, f.pw);
            }
            const idToken = await cred.user.getIdToken();
            const res = await kursApi.signup({
                id_token: idToken,
                firstname_student: f.first.trim(),
                lastname_student: f.last.trim(),
                phone_student: normalizePhone(f.phone) ?? null,
                birth_year: birth,
                school_year: f.year,
                subjects: f.subj,
                self_managed: f.self,
                firstname_parent: f.self ? f.first.trim() : f.pfirst.trim(),
                lastname_parent: f.self ? f.last.trim() : f.plast.trim(),
                email_parent: f.self ? email : f.pemail.trim(),
                phone_parent: (f.self ? normalizePhone(f.phone) : normalizePhone(f.pphone)) ?? null,
                contact_consent: true,
                consent_text_version: CONSENT_TEXT_VERSION,
            });
            try {
                storeLogin(await postLogin(idToken)); // also gives a tutoring parent their parent token back
            } catch {
                const parent = !!res.kinds?.includes("student_parent");
                storeLogin({ user_id: res.user_id, kinds: res.kinds, kurs_token: res.token, token: parent ? undefined : res.token });
            }
            setDone(res.status);
            window.scrollTo({ top: 0 });
        } catch (e) {
            if (e instanceof FirebaseError) {
                setSubmitError(
                    e.code === "auth/invalid-credential" || e.code === "auth/wrong-password"
                        ? "E-posten er allerede i bruk. Skriv passordet du bruker hos Enkel Læring, eller bruk en annen e-post."
                        : e.code === "auth/weak-password"
                          ? "Passordet er for svakt. Velg et lengre passord."
                          : "Kunne ikke opprette kontoen. Sjekk e-post og passord og prøv igjen.",
                );
            } else if (e instanceof ApiError && e.status < 500) {
                setSubmitError(e.message || "Kunne ikke opprette kontoen.");
            } else {
                setSubmitError("Noe gikk galt. Prøv igjen om litt.");
            }
        } finally {
            setBusy(false);
        }
    }

    if (done) {
        return (
            <div className="flex flex-col gap-4 xl:gap-5">
                <h1 className="sr-only">Kontoen er opprettet</h1>
                <Feedback kind="ok" title="Kontoen er opprettet" body={`Velkommen, ${f.first.trim()}!`} />
                {done === "pending_parent" && (
                    <Card className="bg-stone-50 dark:bg-stone-900">
                        <h2 className="text-lg font-semibold">Venter på foresatt</h2>
                        <p className={muted}>
                            Vi har sendt en e-post til {f.pemail.trim()}. Du kan se videoer og regler nå. Øving med lagret fremgang åpner når foresatt har
                            bekreftet.
                        </p>
                    </Card>
                )}
                {done === "active" && !f.self && (
                    <p className={cn("text-sm", muted)}>
                        Foresatt ({f.pemail.trim()}) får en e-post om kontoen. Er hen allerede kunde hos Enkel Læring, kobles kontoene når hen bekrefter.
                    </p>
                )}
                <div className="flex flex-wrap gap-2">
                    <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                        {/* Only rendered after signup (client side), so reading the URL here can't break hydration. */}
                        {returnPath() ? <Link href={returnPath()!}>Tilbake til leksjonen</Link> : <Link href={`/kurs/${f.subj[0]}`}>Gå til {name(f.subj[0])}</Link>}
                    </Button>
                    <Button asChild variant="outline" className={TAP}>
                        <Link href="/kurs/min-side">Til Min side</Link>
                    </Button>
                </div>
            </div>
        );
    }

    const steps = ["Elev", "Foresatt", "Samtykke"];
    return (
        <div className="flex flex-col gap-4 xl:gap-5">
            <ol aria-label="Steg" className="mb-2 mt-2 flex gap-2 xl:mb-4">
                {steps.map((s, i) => (
                    <li
                        key={s}
                        aria-current={i + 1 === step ? "step" : undefined}
                        className={cn("flex flex-1 flex-col gap-1.5 text-sm", i + 1 === step ? "font-semibold" : muted)}
                    >
                        <span className={cn("h-1 rounded-full", i + 1 <= step ? "bg-yellow-600" : "bg-stone-300 dark:bg-stone-700")} />
                        <span className={cn(i + 1 !== step && "max-sm:hidden")}>
                            {i + 1}. {s}
                        </span>
                    </li>
                ))}
            </ol>

            {step === 1 && (
                <>
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Lag gratis konto</h1>
                    <p className={muted}>Steg 1 av 3: om deg som elev.</p>
                    <div className="grid gap-3 sm:grid-cols-2 xl:gap-5">
                        <Field id="su-first" label="Fornavn" autoComplete="given-name" value={f.first} onChange={(e) => set("first", e.target.value)} error={err.first} />
                        <Field id="su-last" label="Etternavn" autoComplete="family-name" value={f.last} onChange={(e) => set("last", e.target.value)} error={err.last} />
                    </div>
                    <Field id="su-email" label="E-post" type="email" autoComplete="email" value={f.email} onChange={(e) => set("email", e.target.value)} error={err.email} />
                    <Field id="su-pw" label="Passord (minst 8 tegn)" type="password" autoComplete="new-password" value={f.pw} onChange={(e) => set("pw", e.target.value)} error={err.pw} />
                    <Field id="su-phone" label="Mobil" type="tel" autoComplete="tel" optional value={f.phone} onChange={(e) => set("phone", e.target.value)} error={err.phone} />
                    <div className="grid gap-3 sm:grid-cols-2 xl:gap-5">
                        <Field
                            id="su-birth" label="Fødselsår" inputMode="numeric" placeholder="f.eks. 2010" maxLength={4}
                            value={f.birth} onChange={(e) => set("birth", e.target.value.replace(/\D/g, ""))} error={err.birth}
                        />
                        <SchoolYearSelect value={f.year} onChange={(v) => set("year", v)} error={err.year} />
                    </div>
                    <SubjectChips subjects={subjects} value={f.subj} onChange={(v) => set("subj", v)} error={err.subj} />
                    <div className="flex justify-end">
                        <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={next}>
                            Neste
                        </Button>
                    </div>
                </>
            )}

            {step === 2 && (
                <>
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Foresatt</h1>
                    <p className={muted}>Steg 2 av 3. Vi trenger en foresatt for elever under 18 år.</p>
                    {needsConsent && (
                        <Feedback
                            kind="unk"
                            title="En foresatt må bekrefte kontoen"
                            body="En foresatt må bekrefte kontoen på e-post før du kan lagre fremgang. Vi sender e-posten når du har opprettet kontoen."
                        />
                    )}
                    <div className={cn("flex items-start gap-3", !canSelf && "opacity-60")}>
                        <Checkbox
                            id="su-self" className="mt-0.5 size-[22px]" checked={f.self} disabled={!canSelf}
                            onCheckedChange={(v) => { set("self", v === true); setErr({}); }}
                            aria-describedby="su-self-why"
                        />
                        <Label htmlFor="su-self" className={cn("flex flex-col gap-0.5 text-[15px]", canSelf ? "cursor-pointer" : "cursor-not-allowed")}>
                            <b>Jeg styrer kontoen selv</b>
                            <span id="su-self-why" className={cn("text-sm font-normal", muted)}>
                                {canSelf
                                    ? "Dine egne opplysninger brukes også som foresatt. Ingen e-post sendes til en foresatt."
                                    : `Bare for elever som er 18 år eller eldre. Du er ${age ?? "?"} år.`}
                            </span>
                        </Label>
                    </div>
                    {f.self ? (
                        <Card className="bg-stone-50 text-sm dark:bg-stone-900">
                            <span>
                                <b>Foresatt:</b> {f.first} {f.last} · {f.email}
                                {f.phone ? ` · ${f.phone}` : ""}
                            </span>
                        </Card>
                    ) : (
                        <>
                            <div className="grid gap-3 sm:grid-cols-2 xl:gap-5">
                                <Field id="su-pfirst" label="Fornavn til foresatt" autoComplete="off" value={f.pfirst} onChange={(e) => set("pfirst", e.target.value)} error={err.pfirst} />
                                <Field id="su-plast" label="Etternavn til foresatt" autoComplete="off" value={f.plast} onChange={(e) => set("plast", e.target.value)} error={err.plast} />
                            </div>
                            <div className="grid gap-3 sm:grid-cols-2 xl:gap-5">
                                <Field id="su-pemail" label="E-post til foresatt" type="email" autoComplete="off" value={f.pemail} onChange={(e) => set("pemail", e.target.value)} error={err.pemail} />
                                <Field id="su-pphone" label="Mobil til foresatt" type="tel" autoComplete="off" optional value={f.pphone} onChange={(e) => set("pphone", e.target.value)} error={err.pphone} />
                            </div>
                            <p className={cn("text-sm", muted)}>Er foresatt allerede kunde hos Enkel Læring? Bruk samme e-post, så kobles kontoene når hen bekrefter.</p>
                        </>
                    )}
                    <div className="flex justify-between gap-2">
                        <Button variant="outline" className={TAP} onClick={() => { setErr({}); setStep(1); }}>
                            Tilbake
                        </Button>
                        <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={next}>
                            Neste
                        </Button>
                    </div>
                </>
            )}

            {step === 3 && (
                <>
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Samtykke</h1>
                    <p className={muted}>Steg 3 av 3. Se over og opprett kontoen.</p>
                    <Card className="gap-1 bg-stone-50 text-sm dark:bg-stone-900 xl:gap-1.5">
                        <div>
                            <b>Elev:</b> {f.first} {f.last} · {f.email} · født {f.birth} · {f.year}
                        </div>
                        <div>
                            <b>Fag:</b> {f.subj.map(name).join(", ")}
                        </div>
                        <div>
                            <b>Foresatt:</b> {f.self ? "Eleven selv" : [`${f.pfirst} ${f.plast}`, f.pemail, f.pphone].filter((x) => x.trim()).join(" · ")}
                        </div>
                        <button type="button" className="mt-1 min-h-11 self-start text-amber-800 underline underline-offset-2 dark:text-amber-300" onClick={() => setStep(1)}>
                            Endre
                        </button>
                    </Card>
                    <div className="flex items-start gap-3">
                        <Checkbox id="su-consent" className="mt-0.5 size-[22px]" checked={f.consent} onCheckedChange={(v) => set("consent", v === true)} aria-describedby="su-cwhy" />
                        <Label htmlFor="su-consent" className="cursor-pointer text-[15px] font-normal leading-normal">
                            {CONSENT_TEXT} <span className={muted}>(påkrevd)</span>
                        </Label>
                    </div>
                    <p id="su-cwhy" className={cn("text-sm", muted)}>
                        Kurset er gratis. Til gjengjeld kan vi kontakte dere om tilbudene våre. Les{" "}
                        <Link href="/privacy" target="_blank" className="text-amber-800 underline underline-offset-2 dark:text-amber-300">
                            personvernerklæringen
                        </Link>
                        .
                    </p>
                    {submitError && <Feedback kind="bad" title="Kontoen ble ikke opprettet" body={submitError} />}
                    <div className="flex justify-between gap-2">
                        <Button variant="outline" className={TAP} onClick={() => setStep(2)} disabled={busy}>
                            Tilbake
                        </Button>
                        <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={create} disabled={!f.consent || busy} aria-disabled={!f.consent}>
                            {busy ? "Oppretter …" : "Opprett konto"}
                        </Button>
                    </div>
                </>
            )}
            <p className={cn("text-center text-sm", muted)}>
                Har du konto?{" "}
                <Link href={loginHref} className="text-amber-800 underline underline-offset-2 dark:text-amber-300">
                    Logg inn
                </Link>
            </p>
        </div>
    );
}
