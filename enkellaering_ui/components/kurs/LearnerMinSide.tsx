"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { Check, ChevronRight, User } from "lucide-react";

import {
    AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader,
    AlertDialogTitle, AlertDialogTrigger,
} from "@/components/ui/alert-dialog";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { RepeatList } from "@/components/kurs/CourseView";
import { Field, SchoolYearSelect, SubjectChips, normalizePhone } from "@/components/kurs/SignupForm";
import { Card, DARK, ErrorCard, Feedback, Ring, TAP, YELLOW, muted } from "@/components/kurs/ui";
import { kursApi, kursErrorText, kursToken, lessonHref, logOut, readKinds } from "@/lib/kurs";
import { cn } from "@/lib/utils";
import type { KursProgress, LearnerProfile } from "@/types/kurs";

type Subject = { id: string; name: string };

const date = (iso: string) => new Date(iso).toLocaleDateString("nb-NO");
const when = (iso: string) => new Date(iso).toLocaleString("nb-NO", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });

export function LearnerMinSide({ subjects }: { subjects: Subject[] }) {
    const router = useRouter();
    const [me, setMe] = useState<LearnerProfile | null>(null);
    const [progress, setProgress] = useState<KursProgress | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [progressError, setProgressError] = useState<string | null>(null);
    const [editing, setEditing] = useState(false);
    const [deleted, setDeleted] = useState(false);
    const [deleteError, setDeleteError] = useState<string | null>(null);

    const load = () => {
        setError(null);
        kursApi.me().then((r) => setMe(r), (e) => setError(kursErrorText(e)));
        kursApi.progress().then(setProgress, (e) => setProgressError(kursErrorText(e)));
    };

    useEffect(() => {
        // Guard on the account kinds from /login: only learners have a course Min side.
        if (!kursToken()) {
            router.replace(readKinds()?.includes("student_parent") ? "/min-side" : "/login");
            return;
        }
        load();
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, []);

    async function remove() {
        setDeleteError(null);
        try {
            await kursApi.deleteMe();
            await logOut();
            setDeleted(true);
            window.scrollTo({ top: 0 });
        } catch (e) {
            setDeleteError(kursErrorText(e));
        }
    }

    if (deleted) {
        return (
            <div className="mx-auto flex w-full max-w-[760px] flex-col gap-4">
                <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Kontoen er slettet</h1>
                <p className={muted}>Profilen, fremgangen og samtykket ditt er slettet. Takk for at du brukte Enkel Læring Kurs.</p>
                <div>
                    <Button asChild variant="secondary" className={cn(TAP, "rounded-full", DARK)}>
                        <Link href="/kurs">Til forsiden</Link>
                    </Button>
                </div>
            </div>
        );
    }
    if (error) return <ErrorCard text={error} onRetry={load} />;
    if (!me) return <p className={muted}>Henter …</p>;

    const name = (id: string) => subjects.find((s) => s.id === id)?.name ?? id;
    const subjectRows = [...new Set([...me.subjects, ...(progress?.subjects.filter((s) => s.topics_started > 0).map((s) => s.id) ?? [])])].map((id) => ({
        id,
        p: progress?.subjects.find((s) => s.id === id),
    }));
    const cont = progress?.continue;

    return (
        <>
            <div className="flex flex-wrap items-end justify-between gap-3">
                <div className="flex flex-col gap-1">
                    <h1 className="text-[clamp(26px,5vw,40px)] font-semibold tracking-tight">Hei, {me.firstname_student}!</h1>
                    <p className={muted}>Kurs · Min side</p>
                </div>
                {cont && (
                    <Button asChild variant="secondary" className={cn(TAP, YELLOW)}>
                        <Link href={lessonHref(cont.ref)}>Fortsett: {cont.title}</Link>
                    </Button>
                )}
            </div>
            {me.status === "pending_parent" && (
                <Feedback
                    kind="unk"
                    title="Venter på samtykke fra foresatt"
                    body={`Vi har sendt en e-post til ${me.email_parent ?? "foresatt"}. Du kan se videoer og regler nå. Øving med lagret fremgang åpner når foresatt har bekreftet.`}
                />
            )}

            <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_380px] xl:gap-10">
                <div className="flex min-w-0 flex-col gap-3 xl:gap-5">
                    <Card>
                        <h2 className="text-2xl font-semibold">Fremgang</h2>
                        {progressError && <p className={cn("text-sm", muted)}>{progressError}</p>}
                        {subjectRows.map(({ id, p }) => (
                            <Link key={id} href={`/kurs/${id}`} className="flex min-h-14 items-center gap-4 text-stone-900 dark:text-stone-50">
                                <Ring pct={p ? p.progress : null} />
                                <span className="flex flex-1 flex-col">
                                    <b>{name(id)}</b>
                                    <span className={cn("text-sm", muted)}>{p ? `${p.topics_started} av ${p.topics_total} temaer startet` : "Ikke startet"}</span>
                                </span>
                                <ChevronRight className={cn("size-[18px]", muted)} aria-hidden />
                            </Link>
                        ))}
                        <button type="button" className="min-h-11 self-start text-sm text-amber-800 underline underline-offset-2 dark:text-amber-300" onClick={() => setEditing(true)}>
                            Legg til fag
                        </button>
                    </Card>
                    <Card>
                        <h2 className="text-2xl font-semibold">Siste aktivitet</h2>
                        {progress && progress.recent.length === 0 && <p className={cn("text-sm", muted)}>Ingen aktivitet ennå.</p>}
                        {progress && progress.recent.length > 0 && (
                            <Table>
                                <TableHeader>
                                    <TableRow>
                                        <TableHead>Når</TableHead>
                                        <TableHead className="max-sm:hidden">Hva</TableHead>
                                        <TableHead>Tema</TableHead>
                                        <TableHead>Resultat</TableHead>
                                    </TableRow>
                                </TableHeader>
                                <TableBody>
                                    {progress.recent.map((a, i) => (
                                        <TableRow key={i}>
                                            <TableCell>{when(a.at)}</TableCell>
                                            <TableCell className="max-sm:hidden">{a.label}</TableCell>
                                            <TableCell className="whitespace-normal">
                                                {a.title}
                                                <span className={cn("block text-xs sm:hidden", muted)}>{a.label}</span>
                                            </TableCell>
                                            <TableCell>{a.result}</TableCell>
                                        </TableRow>
                                    ))}
                                </TableBody>
                            </Table>
                        )}
                    </Card>
                </div>

                <aside className="flex flex-col gap-3 xl:gap-5">
                    {progress && <RepeatList items={progress.repeat} withSubject />}
                    <Card className="text-sm">
                        <h3 className="flex items-center gap-2 text-lg font-semibold">
                            <User className="size-[18px]" aria-hidden /> Profil
                        </h3>
                        <div>
                            <b>
                                {me.firstname_student} {me.lastname_student}
                            </b>
                            <br />
                            {me.email_student}
                            {me.phone_student && (
                                <>
                                    <br />
                                    {me.phone_student}
                                </>
                            )}
                            <br />
                            Født {me.birth_year} · {me.school_year}
                        </div>
                        <div>
                            <b>Foresatt</b>
                            <br />
                            {me.self_managed ? "Du styrer kontoen selv" : [`${me.firstname_parent ?? ""} ${me.lastname_parent ?? ""}`.trim(), me.email_parent].filter(Boolean).join(" · ") || "–"}
                            {me.linked && (
                                <>
                                    <br />
                                    <Badge variant="secondary" className="mt-1 gap-1 font-normal text-green-800 dark:text-green-300">
                                        <Check className="size-3.5" aria-hidden /> Koblet til foresatt
                                    </Badge>
                                </>
                            )}
                        </div>
                        <div>
                            <b>Samtykke til kontakt</b>
                            <br />
                            <span className={muted}>{me.marketing_consent_at ? `Gitt ${date(me.marketing_consent_at)}` : "–"}</span>
                        </div>
                        <div className="flex flex-wrap gap-2">
                            <Button variant="outline" size="sm" className="h-11" onClick={() => setEditing(true)}>
                                Endre profil
                            </Button>
                            <Button variant="ghost" size="sm" className="h-11" onClick={async () => { await logOut(); router.push("/kurs"); }}>
                                Logg ut
                            </Button>
                        </div>
                    </Card>
                    <Card className="border-red-300 text-sm dark:border-red-900">
                        <h3 className="text-lg font-semibold">Slett konto</h3>
                        <p className={muted}>Sletter profil, fremgang og samtykke. Det kan ikke angres.</p>
                        {deleteError && <p className="text-red-700 dark:text-red-400">{deleteError}</p>}
                        <AlertDialog>
                            <AlertDialogTrigger asChild>
                                <Button variant="destructive" size="sm" className="h-11 self-start bg-red-700 text-white hover:bg-red-800 dark:bg-red-700 dark:text-white dark:hover:bg-red-800">
                                    Slett konto
                                </Button>
                            </AlertDialogTrigger>
                            <AlertDialogContent>
                                <AlertDialogHeader>
                                    <AlertDialogTitle>Slette kontoen?</AlertDialogTitle>
                                    <AlertDialogDescription>
                                        Profil, fremgang og samtykke slettes for godt. Koblingen til foresatt fjernes. Dette kan ikke angres.
                                    </AlertDialogDescription>
                                </AlertDialogHeader>
                                <AlertDialogFooter>
                                    <AlertDialogCancel className="h-11">Avbryt</AlertDialogCancel>
                                    <AlertDialogAction className="h-11 bg-red-700 text-white hover:bg-red-800 dark:bg-red-700 dark:text-white dark:hover:bg-red-800" onClick={remove}>
                                        Slett konto
                                    </AlertDialogAction>
                                </AlertDialogFooter>
                            </AlertDialogContent>
                        </AlertDialog>
                    </Card>
                </aside>
            </div>
            {editing && <EditProfile me={me} subjects={subjects} onClose={() => setEditing(false)} onSaved={(l) => { setMe(l); setEditing(false); }} />}
        </>
    );
}

function EditProfile({ me, subjects, onClose, onSaved }: { me: LearnerProfile; subjects: Subject[]; onClose: () => void; onSaved: (l: LearnerProfile) => void }) {
    const [f, setF] = useState({ first: me.firstname_student, last: me.lastname_student, phone: me.phone_student ?? "", year: me.school_year, subj: me.subjects });
    const [err, setErr] = useState<Record<string, string>>({});
    const [busy, setBusy] = useState(false);
    const [saveError, setSaveError] = useState<string | null>(null);

    async function save() {
        const e: Record<string, string> = {};
        if (!f.first.trim()) e.first = "Skriv fornavnet ditt.";
        if (!f.last.trim()) e.last = "Skriv etternavnet ditt.";
        if (normalizePhone(f.phone) === undefined) e.phone = "Skriv et norsk mobilnummer med 8 siffer.";
        if (!f.subj.length) e.subj = "Velg minst ett fag.";
        setErr(e);
        if (Object.keys(e).length) return;
        setBusy(true);
        setSaveError(null);
        try {
            const learner = await kursApi.updateMe({
                firstname_student: f.first.trim(),
                lastname_student: f.last.trim(),
                phone_student: normalizePhone(f.phone) ?? null,
                school_year: f.year,
                subjects: f.subj,
            });
            onSaved(learner);
        } catch (x) {
            setSaveError(kursErrorText(x));
        } finally {
            setBusy(false);
        }
    }

    return (
        <Dialog open onOpenChange={(o) => !o && onClose()}>
            <DialogContent className="max-h-[90vh] overflow-y-auto" aria-describedby={undefined}>
                <DialogHeader>
                    <DialogTitle>Endre profil</DialogTitle>
                </DialogHeader>
                <div className="flex flex-col gap-3">
                    <div className="grid gap-3 sm:grid-cols-2">
                        <Field id="su-first" label="Fornavn" value={f.first} onChange={(e) => setF({ ...f, first: e.target.value })} error={err.first} />
                        <Field id="su-last" label="Etternavn" value={f.last} onChange={(e) => setF({ ...f, last: e.target.value })} error={err.last} />
                    </div>
                    <Field id="su-phone" label="Mobil" type="tel" optional value={f.phone} onChange={(e) => setF({ ...f, phone: e.target.value })} error={err.phone} />
                    <SchoolYearSelect value={f.year} onChange={(v) => setF({ ...f, year: v })} />
                    <SubjectChips subjects={subjects} value={f.subj} onChange={(v) => setF({ ...f, subj: v })} error={err.subj} />
                    <p className={cn("text-sm", muted)}>Fødselsåret kan ikke endres.</p>
                    {saveError && <p className="text-sm text-red-700 dark:text-red-400">{saveError}</p>}
                </div>
                <DialogFooter className="gap-2">
                    <Button variant="outline" className={TAP} onClick={onClose}>
                        Avbryt
                    </Button>
                    <Button variant="secondary" className={cn(TAP, "rounded-full", DARK)} onClick={save} disabled={busy}>
                        {busy ? "Lagrer …" : "Lagre"}
                    </Button>
                </DialogFooter>
            </DialogContent>
        </Dialog>
    );
}
