import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { MessageBubble } from "@/components/pensum/ChatPanel";
import { ContinueSharedChat } from "@/components/pensum/ContinueSharedChat";
import { PublicCard, PublicShell } from "@/components/pensum/PublicShell";
import { fetchSharedChat } from "@/lib/pensum";

// The owner can revoke the link at any time, so never cache or index this page.
export const dynamic = "force-dynamic";
export const metadata: Metadata = {
    title: "Delt chat | Pensumhjelp",
    robots: { index: false, follow: false },
};

export default async function SharedChatPage({ params }: { params: Promise<{ token: string }> }) {
    const { token } = await params;
    const chat = await fetchSharedChat(token);
    if (!chat) notFound();
    return (
        <PublicShell crumbs={[{ label: "Pensumhjelp", href: "/pensum" }, { label: "Delt chat" }]}>
            <div className="flex flex-col gap-1 rounded-lg border border-yellow-300 bg-yellow-50 px-4 py-3 dark:border-yellow-900 dark:bg-yellow-950/40">
                <span className="font-semibold">Delt chat · {chat.title}</span>
                <span className="text-sm text-stone-700 dark:text-stone-300">
                    Delt av {chat.shared_by_role === "teacher" ? "læreren din" : "en elev"} · kun lesing
                </span>
            </div>
            <PublicCard>
                <div className="flex flex-col gap-3">
                    {chat.messages.map((m) => (
                        <MessageBubble key={m.id} message={m} />
                    ))}
                </div>
            </PublicCard>
            <ContinueSharedChat token={token} />
        </PublicShell>
    );
}
