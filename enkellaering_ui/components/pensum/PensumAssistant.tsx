"use client";

import { useEffect, useState } from "react";
import { toast } from "sonner";
import Link from "next/link";
import { ArrowLeft, MessageSquare } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Sheet, SheetContent, SheetHeader, SheetTitle, SheetTrigger } from "@/components/ui/sheet";
import { Skeleton } from "@/components/ui/skeleton";
import { ChapterOverview } from "@/components/pensum/ChapterOverview";
import { ChatPanel } from "@/components/pensum/ChatPanel";
import { SubjectChapterPicker } from "@/components/pensum/SubjectChapterPicker";
import { useFetch } from "@/hooks/use-fetch";
import { useMediaQuery } from "@/hooks/use-media-query";
import { LAST_CHAPTER_KEY, PENDING_COPY_KEY, pensumApi } from "@/lib/pensum";
import type { Catalog, ChapterResponse, TaskSummary } from "@/types/pensum";

type Selection = { subjectId: string; chapterId: string };

function readLast(): Selection | null {
    try {
        const raw = localStorage.getItem(LAST_CHAPTER_KEY);
        return raw ? (JSON.parse(raw) as Selection) : null;
    } catch {
        return null;
    }
}

/** Pensumhjelp as a full-screen page (/min-side/ai) for teachers and students: overview on the left, chat on the right. */
export function PensumAssistant() {
    const [catalog, catalogLoading, catalogError] = useFetch<Catalog | null>("/pensum/catalog", (j) => j as Catalog, null, { auth: false });
    const [selection, setSelection] = useState<Selection | null>(null);
    const [isTeacher, setIsTeacher] = useState(false);
    const [prefill, setPrefill] = useState<{ text: string; nonce: number } | null>(null);
    const [openChatId, setOpenChatId] = useState<string | null>(null);
    const [sheetOpen, setSheetOpen] = useState(false);
    const isDesktop = useMediaQuery("(min-width: 1024px)");

    const path = selection ? `/pensum/kb/${selection.subjectId}/${selection.chapterId}` : null;
    const [chapter, chapterLoading, chapterError] = useFetch<ChapterResponse | null>(path, (j) => j as ChapterResponse, null, { auth: false });

    useEffect(() => {
        setIsTeacher(localStorage.getItem("isTeacher") === "true");
    }, []);

    // Pick the last chapter used, else the first published one.
    useEffect(() => {
        if (!catalog || selection) return;
        const subjects = catalog.stages.flatMap((g) => g.subjects);
        const last = readLast();
        const valid = last && subjects.some((s) => s.id === last.subjectId && s.chapters.some((c) => c.id === last.chapterId));
        if (valid) setSelection(last);
        else if (subjects[0]?.chapters[0]) setSelection({ subjectId: subjects[0].id, chapterId: subjects[0].chapters[0].id });
    }, [catalog, selection]);

    // Finish a "Fortsett i egen chat" that started on a shared-chat page before login.
    useEffect(() => {
        const token = localStorage.getItem(PENDING_COPY_KEY);
        if (!token) return;
        localStorage.removeItem(PENDING_COPY_KEY);
        pensumApi
            .copyShared(token)
            .then(({ chat }) => {
                setSelection({ subjectId: chat.subject_id, chapterId: chat.chapter_id });
                setOpenChatId(chat.id);
                if (!window.matchMedia("(min-width: 1024px)").matches) setSheetOpen(true);
                toast.success("Du har fått din egen kopi av chatten");
            })
            .catch((e) => toast.error(e instanceof Error ? e.message : "Kunne ikke kopiere chatten"));
    }, []);

    const choose = (subjectId: string, chapterId: string) => {
        const next = { subjectId, chapterId };
        setSelection(next);
        setOpenChatId(null);
        try {
            localStorage.setItem(LAST_CHAPTER_KEY, JSON.stringify(next));
        } catch {
            // private mode: just don't remember
        }
    };

    const sendToChat = (task: TaskSummary) => {
        const source = task.source ? ` (bygger på ${task.source.exam}, del ${task.source.part}, oppgave ${task.source.task})` : "";
        setPrefill({ text: `Hjelp meg med oppgaven «${task.title}»${source}.`, nonce: Date.now() });
        // From lg up the chat is already on screen next to the overview; the sheet is only for smaller screens.
        if (!window.matchMedia("(min-width: 1024px)").matches) setSheetOpen(true);
    };

    const chapterTitle = chapter?.chapter.title ?? "kapittelet";
    const chatPanel = selection && (
        <ChatPanel
            subjectId={selection.subjectId}
            chapterId={selection.chapterId}
            chapterTitle={chapterTitle}
            isTeacher={isTeacher}
            prefill={prefill}
            openChatId={openChatId}
            onChatChange={setOpenChatId}
            className="h-full"
        />
    );

    return (
        <div className="flex h-[100dvh] w-full min-w-0 flex-col bg-white text-stone-900 dark:bg-stone-950 dark:text-stone-100">
            {/* Slim top bar: the page has no site sidebar, so this is the way back */}
            <header className="flex shrink-0 items-center gap-3 border-b border-stone-200 px-3 py-2 pt-[max(0.5rem,env(safe-area-inset-top))] dark:border-stone-800 sm:px-4">
                <Button asChild variant="ghost" size="sm" className="max-lg:h-10">
                    <Link href={isTeacher ? "/min-side-laerer" : "/min-side"}>
                        <ArrowLeft /> Min side
                    </Link>
                </Button>
                <div className="flex min-w-0 items-center gap-2">
                    <h1 className="truncate text-lg font-semibold tracking-tight">Pensumhjelp</h1>
                    <Badge className="bg-yellow-400 text-yellow-950 hover:bg-yellow-400">KI · beta</Badge>
                </div>
            </header>

            <div className="flex min-h-0 flex-1">
                {/* Overview: scrolls by itself */}
                <main className="min-w-0 flex-1 overflow-y-auto">
                    <div className="mx-auto flex w-full max-w-5xl flex-col gap-6 px-4 py-5 sm:px-6 lg:px-8 lg:py-8">
                        <p className="text-sm text-stone-600 dark:text-stone-400">
                            Velg fag og kapittel, så ser du hva som er pensum: regler, nøkkelpunkter, eksamensoppgaver og øving. Alt bygger på
                            læreplanen (LK20) og tidligere eksamener.
                        </p>
                        {catalogLoading && <Skeleton className="h-24 w-full" />}
                        {catalogError && <p className="text-sm text-red-700">Kunne ikke hente fagene: {catalogError}</p>}
                        {catalog && (
                            <SubjectChapterPicker
                                catalog={catalog}
                                subjectId={selection?.subjectId ?? null}
                                chapterId={selection?.chapterId ?? null}
                                onChange={choose}
                            />
                        )}
                        <div className="border-t border-stone-200 pt-6 dark:border-stone-800">
                            {chapterLoading && <Skeleton className="h-96 w-full" />}
                            {chapterError && <p className="text-sm text-red-700">Kunne ikke hente kapittelet: {chapterError}</p>}
                            {chapter && !chapterLoading && <ChapterOverview data={chapter} onSendToChat={sendToChat} titleAs="h2" />}
                        </div>
                    </div>
                </main>

                {/* Desktop: chat as a full-height column on the right */}
                <aside aria-label="Chat" className="hidden w-[400px] shrink-0 flex-col border-l border-stone-200 bg-stone-50 p-4 dark:border-stone-800 dark:bg-stone-900 lg:flex xl:w-[460px]">
                    {/* Mount only on desktop: a hidden second ChatPanel doubles fetches and duplicates the textarea id the Sheet's label points to. */}
                    <div className="min-h-0 flex-1">{isDesktop && chatPanel}</div>
                </aside>
            </div>

            {/* Phones and tablets: chat bar pinned to the bottom edge, opens the chat in a sheet */}
            <div className="shrink-0 border-t border-stone-200 bg-white px-3 pt-3 pb-[max(0.75rem,env(safe-area-inset-bottom))] dark:border-stone-800 dark:bg-stone-950 lg:hidden">
                <Sheet open={sheetOpen} onOpenChange={setSheetOpen}>
                    <SheetTrigger asChild>
                        <Button variant="secondary" className="h-11 w-full bg-yellow-400 text-yellow-950 hover:bg-yellow-300">
                            <MessageSquare /> Spør om {chapterTitle.toLowerCase()}
                        </Button>
                    </SheetTrigger>
                    <SheetContent side="bottom" className="flex h-[90dvh] flex-col" aria-describedby={undefined}>
                        <SheetHeader>
                            <SheetTitle>Pensumhjelp</SheetTitle>
                        </SheetHeader>
                        <div className="min-h-0 flex-1">{chatPanel}</div>
                    </SheetContent>
                </Sheet>
            </div>
        </div>
    );
}
