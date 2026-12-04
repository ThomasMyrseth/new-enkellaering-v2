"use client";

import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { toast } from "sonner";
import { History, Link2, Link2Off, Plus, SendHorizontal, Trash2 } from "lucide-react";

import { Button } from "@/components/ui/button";
import {
    DropdownMenu,
    DropdownMenuContent,
    DropdownMenuItem,
    DropdownMenuLabel,
    DropdownMenuSeparator,
    DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { Markdown } from "@/components/pensum/Markdown";
import { copyLink } from "@/components/pensum/TaskBits";
import { kbHref, pensumApi } from "@/lib/pensum";
import { cn } from "@/lib/utils";
import type { Attachment, Chat, ChatMessage, ChatSummary } from "@/types/pensum";

const ATTACHMENT_LABEL: Record<Attachment["kind"], string> = {
    task: "Oppgave",
    figure: "Figur",
    topic: "Tema",
    chapter: "Kapittel",
    subject: "Fag",
};

export function AttachmentCards({ attachments }: { attachments: Attachment[] }) {
    if (!attachments.length) return null;
    return (
        <div className="flex flex-col gap-2 pt-1">
            {attachments.map((a) => (
                <Link
                    key={a.ref}
                    href={kbHref(a.ref)}
                    className="flex flex-col gap-0.5 rounded-lg border border-stone-200 bg-stone-50 px-3 py-2 hover:bg-stone-100 dark:border-stone-800 dark:bg-stone-900 dark:hover:bg-stone-800"
                >
                    <span className="text-[11px] font-bold uppercase tracking-wide text-sky-800 dark:text-sky-300">{ATTACHMENT_LABEL[a.kind]}</span>
                    <span className="text-sm font-medium text-stone-900 dark:text-stone-100">{a.title} →</span>
                </Link>
            ))}
        </div>
    );
}

export function MessageBubble({ message }: { message: ChatMessage }) {
    if (message.role === "user") {
        return (
            <div className="max-w-[88%] self-end whitespace-pre-wrap rounded-2xl rounded-br-sm bg-stone-900 px-4 py-2.5 text-[15px] text-stone-50 dark:bg-stone-100 dark:text-stone-900">
                {message.content_md}
            </div>
        );
    }
    return (
        <div className="flex max-w-[96%] flex-col gap-2 self-start rounded-2xl rounded-bl-sm border border-stone-200 bg-white px-4 py-3 dark:border-stone-800 dark:bg-stone-950">
            <Markdown>{message.content_md}</Markdown>
            <AttachmentCards attachments={message.attachments} />
        </div>
    );
}

type Props = {
    subjectId: string;
    chapterId: string;
    chapterTitle: string;
    isTeacher: boolean;
    /** Text pushed in from outside (e.g. "Send til chat" on a task); applied to the input when it changes. */
    prefill?: { text: string; nonce: number } | null;
    /** Open this chat (e.g. a copy made from a shared link). */
    openChatId?: string | null;
    /** Called when the open chat changes, so a parent can reopen it after this panel remounts (mobile Sheet). */
    onChatChange?: (chatId: string | null) => void;
    className?: string;
};

export function ChatPanel({ subjectId, chapterId, chapterTitle, isTeacher, prefill, openChatId, onChatChange, className }: Props) {
    const [chats, setChats] = useState<ChatSummary[]>([]);
    const [chat, setChat] = useState<Chat | null>(null);
    const [input, setInput] = useState("");
    const [sending, setSending] = useState(false);
    const [pendingQuestion, setPendingQuestion] = useState<string | null>(null);
    const bottomRef = useRef<HTMLDivElement>(null);

    const refreshList = useCallback(async () => {
        try {
            setChats((await pensumApi.listChats(subjectId, chapterId)).chats);
        } catch {
            setChats([]);
        }
    }, [subjectId, chapterId]);

    const openChat = useCallback(async (id: string) => {
        try {
            setChat((await pensumApi.getChat(id)).chat);
        } catch (e) {
            toast.error(e instanceof Error ? e.message : "Kunne ikke åpne chatten");
        }
    }, []);

    // New chapter: forget the open chat, load this chapter's chats.
    useEffect(() => {
        setChat(null);
        refreshList();
    }, [refreshList]);

    useEffect(() => {
        if (openChatId) openChat(openChatId);
    }, [openChatId, openChat]);

    const openId = chat?.id ?? null;
    useEffect(() => {
        onChatChange?.(openId);
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [openId]);

    useEffect(() => {
        if (prefill?.text) setInput(prefill.text);
    }, [prefill]);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
    }, [chat?.messages.length, pendingQuestion]);

    const send = async (text: string) => {
        const content = text.trim();
        if (!content || sending) return;
        setSending(true);
        setPendingQuestion(content);
        setInput("");
        try {
            const current = chat ?? (await pensumApi.startChat(subjectId, chapterId)).chat;
            // Keep the new chat even if the answer fails, so a retry doesn't create another empty one.
            if (!chat) setChat(current);
            const { message } = await pensumApi.send(current.id, content);
            const now = new Date().toISOString();
            const question: ChatMessage = { id: `local-${now}`, role: "user", content_md: content, created_at: now, attachments: [] };
            setChat({ ...current, messages: [...current.messages, question, message] });
        } catch (e) {
            setInput(content);
            toast.error(e instanceof Error ? e.message : "Noe gikk galt. Prøv igjen.");
        } finally {
            setSending(false);
            setPendingQuestion(null);
            if (!chat) refreshList();
        }
    };

    const share = async () => {
        if (!chat) return;
        try {
            const { share_path } = await pensumApi.share(chat.id);
            setChat({ ...chat, shared: true, share_path });
            await copyLink(share_path, "Lenke kopiert. Alle med lenken kan lese chatten.");
            refreshList();
        } catch (e) {
            toast.error(e instanceof Error ? e.message : "Kunne ikke dele chatten");
        }
    };

    const unshare = async () => {
        if (!chat) return;
        try {
            await pensumApi.unshare(chat.id);
            setChat({ ...chat, shared: false, share_path: null });
            toast.success("Lenken virker ikke lenger");
            refreshList();
        } catch (e) {
            toast.error(e instanceof Error ? e.message : "Kunne ikke stoppe delingen");
        }
    };

    const remove = async () => {
        if (!chat) return;
        try {
            await pensumApi.deleteChat(chat.id);
            setChat(null);
            toast.success("Chatten er slettet");
            refreshList();
        } catch (e) {
            toast.error(e instanceof Error ? e.message : "Kunne ikke slette chatten");
        }
    };

    const suggestions = isTeacher
        ? ["Hva er vanlige feil elever gjør?", "Lag tre oppgaver på eksamensnivå", "Hva er viktigst å gå gjennom?"]
        : ["Forklar enklere", "Gi meg en oppgave å øve på", "Kommer dette på eksamen?"];

    return (
        <div className={cn("flex min-h-0 flex-col gap-3", className)}>
            <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex min-w-0 flex-col">
                    <h3 className="text-lg font-semibold">Chat</h3>
                    {/* The server titles a new chat after its first message; the refreshed list has that title. */}
                    <span className="truncate text-xs text-stone-600 dark:text-stone-400">
                        {chat ? (chats.find((c) => c.id === chat.id)?.title ?? chat.title) : chapterTitle} · lagres automatisk
                    </span>
                </div>
                <div className="flex gap-1.5">
                    <DropdownMenu>
                        <DropdownMenuTrigger asChild>
                            <Button variant="outline" size="sm" className="max-lg:h-10" aria-label="Mine chatter">
                                <History /> <span className="hidden sm:inline">Mine chatter</span>
                            </Button>
                        </DropdownMenuTrigger>
                        <DropdownMenuContent align="end" className="w-72">
                            <DropdownMenuLabel>Chatter i {chapterTitle}</DropdownMenuLabel>
                            <DropdownMenuSeparator />
                            <DropdownMenuItem onSelect={() => setChat(null)}>
                                <Plus className="h-4 w-4" /> Ny chat
                            </DropdownMenuItem>
                            {chats.map((c) => (
                                <DropdownMenuItem key={c.id} onSelect={() => openChat(c.id)} className="flex justify-between gap-2">
                                    <span className="truncate">{c.title}</span>
                                    {c.shared && <Link2 className="h-3.5 w-3.5 shrink-0 text-amber-700" aria-label="Delt" />}
                                </DropdownMenuItem>
                            ))}
                        </DropdownMenuContent>
                    </DropdownMenu>
                    {chat && isTeacher && !chat.shared && (
                        <Button variant="outline" size="sm" className="max-lg:h-10" onClick={share}>
                            <Link2 /> Del lenke
                        </Button>
                    )}
                    {chat && (
                        <Button variant="ghost" size="sm" className="max-lg:h-10" onClick={remove} aria-label="Slett chatten">
                            <Trash2 />
                        </Button>
                    )}
                </div>
            </div>

            {chat?.shared && chat.share_path && (
                <div role="status" className="flex flex-col gap-1 rounded-md border border-yellow-300 bg-yellow-50 p-3 text-sm dark:border-yellow-900 dark:bg-yellow-950/40">
                    <span className="font-semibold">Chatten er delt</span>
                    <span className="break-all font-mono text-xs text-stone-700 dark:text-stone-300">{chat.share_path}</span>
                    <span className="text-stone-700 dark:text-stone-300">
                        Alle med lenken kan lese chatten. Innloggede elever kan fortsette i sin egen kopi. Ikke del navn eller personopplysninger.
                    </span>
                    <div className="flex gap-2 pt-1">
                        <Button variant="outline" size="sm" className="max-lg:h-10" onClick={() => copyLink(chat.share_path!)}>
                            Kopier lenke
                        </Button>
                        <Button variant="ghost" size="sm" className="max-lg:h-10" onClick={unshare}>
                            <Link2Off /> Slutt å dele
                        </Button>
                    </div>
                </div>
            )}

            {/* Radix wraps content in a display:table div that grows to the widest KaTeX line; block keeps bubbles inside the panel. */}
            <ScrollArea className="min-h-[200px] flex-1 rounded-lg [&_[data-radix-scroll-area-viewport]>div]:!block">
                <div className="flex flex-col gap-3 pr-2">
                    {!chat?.messages.length && !pendingQuestion && (
                        <p className="rounded-lg border border-dashed border-stone-300 p-4 text-sm text-stone-600 dark:border-stone-700 dark:text-stone-400">
                            Spør om {chapterTitle.toLowerCase()}: hva som er pensum, forklaringer, oppgaver eller eksamen. Svarene bygger på
                            kunnskapsbasen og viser hvor de kommer fra.
                        </p>
                    )}
                    {chat?.messages.map((m) => <MessageBubble key={m.id} message={m} />)}
                    {pendingQuestion && (
                        <>
                            <div className="max-w-[88%] self-end whitespace-pre-wrap rounded-2xl rounded-br-sm bg-stone-900 px-4 py-2.5 text-[15px] text-stone-50 dark:bg-stone-100 dark:text-stone-900">
                                {pendingQuestion}
                            </div>
                            <div className="flex w-3/4 flex-col gap-2 self-start" aria-live="polite">
                                <span className="text-sm text-stone-600 dark:text-stone-400">Tenker …</span>
                                {/* stone-200: the default stone-100 vanishes on the stone-50 chat background */}
                                <Skeleton className="h-4 w-full bg-stone-200 dark:bg-stone-700" />
                                <Skeleton className="h-4 w-5/6 bg-stone-200 dark:bg-stone-700" />
                            </div>
                        </>
                    )}
                    <div ref={bottomRef} />
                </div>
            </ScrollArea>

            <div className="flex flex-wrap gap-1.5">
                {suggestions.map((s) => (
                    <Button key={s} variant="outline" size="sm" className="rounded-full max-lg:h-10" disabled={sending} onClick={() => send(s)}>
                        {s}
                    </Button>
                ))}
            </div>

            <form
                className="flex items-end gap-2"
                onSubmit={(e) => {
                    e.preventDefault();
                    send(input);
                }}
            >
                <label htmlFor={`pensum-chat-${chapterId}`} className="sr-only">
                    Ditt spørsmål
                </label>
                <Textarea
                    id={`pensum-chat-${chapterId}`}
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={(e) => {
                        if (e.key === "Enter" && !e.shiftKey) {
                            e.preventDefault();
                            send(input);
                        }
                    }}
                    rows={2}
                    maxLength={2000}
                    placeholder={`Spør om ${chapterTitle.toLowerCase()} …`}
                    className="min-h-[48px] resize-y"
                />
                <Button
                    type="submit"
                    variant="secondary"
                    size="icon"
                    disabled={sending || !input.trim()}
                    aria-label="Send"
                    className="h-12 w-12 shrink-0 bg-yellow-400 text-yellow-950 hover:bg-yellow-300"
                >
                    <SendHorizontal />
                </Button>
            </form>
            <span className="text-xs text-stone-600 dark:text-stone-400">
                Svarene lages av KI ut fra Enkel Lærings kunnskapsbase. Sjekk alltid mot læreplanen.
            </span>
        </div>
    );
}
