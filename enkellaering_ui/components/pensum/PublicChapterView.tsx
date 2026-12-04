"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { Button } from "@/components/ui/button";
import { ChapterOverview } from "@/components/pensum/ChapterOverview";
import { ChatPanel } from "@/components/pensum/ChatPanel";
import type { ChapterResponse, TaskSummary } from "@/types/pensum";

/** Public chapter page: the overview for everyone, the chat for logged-in teachers and students. */
export function PublicChapterView({ data }: { data: ChapterResponse }) {
    const [loggedIn, setLoggedIn] = useState(false);
    const [isTeacher, setIsTeacher] = useState(false);
    const [prefill, setPrefill] = useState<{ text: string; nonce: number } | null>(null);

    useEffect(() => {
        setLoggedIn(!!localStorage.getItem("token") && localStorage.getItem("isAuthenticated") === "true");
        setIsTeacher(localStorage.getItem("isTeacher") === "true");
    }, []);

    const sendToChat = (task: TaskSummary) => {
        setPrefill({ text: `Hjelp meg med oppgaven «${task.title}».`, nonce: Date.now() });
        // Below lg the chat sits under the whole overview; bring it into view. No-op on desktop, where it is already visible.
        document.getElementById(`pensum-chat-${data.chapter.id}`)?.scrollIntoView({ behavior: "smooth", block: "nearest" });
    };

    // grid-cols-1 is minmax(0,1fr): without it the phone column grows to the widest KaTeX line in the chat.
    return (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(340px,400px)]">
            <div className="min-w-0 rounded-lg border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-950 sm:p-7">
                <ChapterOverview data={data} onSendToChat={loggedIn ? sendToChat : undefined} titleAs="h1" />
            </div>
            <aside>
                <div className={`sticky top-4 flex flex-col rounded-lg border border-stone-200 bg-stone-50 p-4 dark:border-stone-800 dark:bg-stone-900 ${loggedIn ? "lg:h-[calc(100vh-2rem)]" : ""}`}>
                    {loggedIn ? (
                        <ChatPanel
                            subjectId={data.subject.id}
                            chapterId={data.chapter.id}
                            chapterTitle={data.chapter.title}
                            isTeacher={isTeacher}
                            prefill={prefill}
                            className="h-[70vh] lg:h-full"
                        />
                    ) : (
                        <div className="flex flex-col gap-3">
                            <h3 className="text-lg font-semibold">Spør om {data.chapter.title.toLowerCase()}</h3>
                            <p className="text-sm text-stone-700 dark:text-stone-300">
                                Lærere og elever hos Enkel Læring kan stille spørsmål om pensum, få forklaringer og lage nye oppgaver.
                            </p>
                            <div className="flex flex-wrap gap-2">
                                <Button asChild variant="secondary" className="bg-yellow-400 text-yellow-950 hover:bg-yellow-300">
                                    <Link href="/login">Logg inn som elev</Link>
                                </Button>
                                <Button asChild variant="outline">
                                    <Link href="/login-laerer">Logg inn som lærer</Link>
                                </Button>
                            </div>
                        </div>
                    )}
                </div>
            </aside>
        </div>
    );
}
