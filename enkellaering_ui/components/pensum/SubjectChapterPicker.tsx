"use client";

import { Button } from "@/components/ui/button";
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectTrigger, SelectValue } from "@/components/ui/select";
import { cn } from "@/lib/utils";
import type { Catalog } from "@/types/pensum";

type Props = {
    catalog: Catalog;
    subjectId: string | null;
    chapterId: string | null;
    onChange: (subjectId: string, chapterId: string) => void;
};

const STAGE_LABEL: Record<string, string> = {
    "7. trinn": "Barneskole",
    "8. trinn": "Ungdomsskole",
    "9. trinn": "Ungdomsskole",
    "10. trinn": "Ungdomsskole",
};

function Chip({ active, onClick, children }: { active: boolean; onClick: () => void; children: React.ReactNode }) {
    return (
        <Button
            type="button"
            size="sm"
            variant={active ? "secondary" : "outline"}
            aria-pressed={active}
            onClick={onClick}
            className={cn("max-lg:h-10", active && "border border-yellow-500 bg-yellow-400 font-semibold text-yellow-950 hover:bg-yellow-300")}
        >
            {children}
        </Button>
    );
}

export function SubjectChapterPicker({ catalog, subjectId, chapterId, onChange }: Props) {
    const subjects = catalog.stages.flatMap((g) => g.subjects);
    const subject = subjects.find((s) => s.id === subjectId) ?? null;
    const pickSubject = (id: string) => {
        const s = subjects.find((x) => x.id === id);
        if (s?.chapters[0]) onChange(s.id, s.chapters[0].id);
    };

    if (!subjects.length) {
        return <p className="text-sm text-stone-600 dark:text-stone-400">Ingen fag er publisert ennå.</p>;
    }

    // Group stages for display: 7.–10. trinn under Barneskole/Ungdomsskole, VG1–VG3 as they are.
    const groups: { label: string; subjects: typeof subjects }[] = [];
    for (const g of catalog.stages) {
        const label = STAGE_LABEL[g.stage] ?? g.stage;
        const existing = groups.find((x) => x.label === label);
        if (existing) existing.subjects.push(...g.subjects);
        else groups.push({ label, subjects: [...g.subjects] });
    }

    return (
        <div className="flex flex-col gap-4">
            {/* Phones: two selects */}
            <div className="grid grid-cols-2 gap-2 md:hidden">
                <Select value={subjectId ?? ""} onValueChange={pickSubject}>
                    <SelectTrigger aria-label="Fag">
                        <SelectValue placeholder="Velg fag" />
                    </SelectTrigger>
                    <SelectContent>
                        {groups.map((g) => (
                            <SelectGroup key={g.label}>
                                <SelectLabel>{g.label}</SelectLabel>
                                {g.subjects.map((s) => (
                                    <SelectItem key={s.id} value={s.id} className="py-2.5">
                                        {s.name}
                                    </SelectItem>
                                ))}
                            </SelectGroup>
                        ))}
                    </SelectContent>
                </Select>
                <Select value={chapterId ?? ""} onValueChange={(c) => subject && onChange(subject.id, c)} disabled={!subject}>
                    <SelectTrigger aria-label="Kapittel">
                        <SelectValue placeholder="Velg kapittel" />
                    </SelectTrigger>
                    <SelectContent>
                        {subject?.chapters.map((c) => (
                            <SelectItem key={c.id} value={c.id} className="py-2.5">
                                {c.title}
                            </SelectItem>
                        ))}
                    </SelectContent>
                </Select>
            </div>

            {/* Tablets and up: chips */}
            <div className="hidden flex-col gap-2 md:flex">
                <span className="text-xs font-semibold uppercase tracking-wide text-stone-600 dark:text-stone-400">Fag</span>
                <div className="flex flex-wrap gap-x-6 gap-y-3">
                    {groups.map((g) => (
                        <div key={g.label} className="flex flex-col gap-1.5">
                            <span className="text-xs text-stone-600 dark:text-stone-400">{g.label}</span>
                            <div className="flex flex-wrap gap-1.5">
                                {g.subjects.map((s) => (
                                    <Chip key={s.id} active={s.id === subjectId} onClick={() => pickSubject(s.id)}>
                                        {s.name.replace(/^Matematikk /, "")}
                                    </Chip>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            </div>
            {subject && (
                <div className="hidden flex-col gap-2 md:flex">
                    <span className="text-xs font-semibold uppercase tracking-wide text-stone-600 dark:text-stone-400">Kapittel i {subject.name}</span>
                    <div className="flex flex-wrap gap-1.5">
                        {subject.chapters.map((c) => (
                            <Chip key={c.id} active={c.id === chapterId} onClick={() => onChange(subject.id, c.id)}>
                                {c.title}
                            </Chip>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}
