"use client";

import Link from "next/link";
import { Link2, MessageSquare } from "lucide-react";

import { Button } from "@/components/ui/button";
import { LevelBadge, PartBadge, PartView, SourceBox, copyLink } from "@/components/pensum/TaskBits";
import { kbHref } from "@/lib/pensum";
import type { TaskResponse } from "@/types/pensum";

export function TaskView({ data }: { data: TaskResponse }) {
    const { subject, chapter, topic, task } = data;
    const href = kbHref(task.ref);
    return (
        <div className="flex flex-col gap-5">
            <div className="flex flex-col gap-2">
                <div className="flex flex-wrap items-center gap-2">
                    {task.source ? <PartBadge source={task.source} /> : task.level ? <LevelBadge level={task.level} /> : null}
                    <span className="text-xs text-stone-600 dark:text-stone-400">
                        {task.source?.points ? `${task.source.points} poeng · ` : ""}
                        {subject.name} · {chapter.title} · {topic.title}
                    </span>
                </div>
                <h1 className="text-balance text-3xl font-semibold tracking-tight">{task.title}</h1>
            </div>

            {task.source && <SourceBox source={task.source} />}

            {task.parts.map((p) => (
                <PartView key={p.label} part={p} showLabel={task.parts.length > 1} />
            ))}

            <div className="flex flex-wrap items-center gap-2 border-t border-stone-200 pt-4 dark:border-stone-800">
                <Button variant="secondary" className="bg-yellow-400 text-yellow-950 hover:bg-yellow-300" onClick={() => copyLink(href)}>
                    <Link2 /> Del oppgave
                </Button>
                <Button asChild variant="outline">
                    <Link href={`/pensum/${subject.id}/${chapter.id}`}>
                        <MessageSquare /> Spør i chatten om denne
                    </Link>
                </Button>
            </div>
        </div>
    );
}
