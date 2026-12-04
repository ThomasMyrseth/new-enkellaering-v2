"use client";

import { useRouter } from "next/navigation";

import { Button } from "@/components/ui/button";
import { PENDING_COPY_KEY } from "@/lib/pensum";

/** "Fortsett i egen chat": /min-side/ai makes the copy and opens it (PensumAssistant reads PENDING_COPY_KEY). Logged-out users log in first. */
export function ContinueSharedChat({ token }: { token: string }) {
    const router = useRouter();

    const go = () => {
        const loggedIn = !!localStorage.getItem("token") && localStorage.getItem("isAuthenticated") === "true";
        localStorage.setItem(PENDING_COPY_KEY, token);
        // The login pages can't redirect back here: they land on Min side, whose Pensumhjelp button forwards to /min-side/ai.
        router.push(loggedIn ? "/min-side/ai" : "/login");
    };

    return (
        <div className="flex flex-col items-center gap-2 rounded-lg border border-stone-200 bg-white p-4 text-center dark:border-stone-800 dark:bg-stone-950">
            <Button
                variant="secondary"
                className="h-12 w-full max-w-sm bg-yellow-400 text-base font-semibold text-yellow-950 hover:bg-yellow-300"
                onClick={go}
            >
                Fortsett i egen chat
            </Button>
            <span className="text-xs text-stone-600 dark:text-stone-400">Krever innlogging. Du får din egen kopi; lærerens chat endres ikke.</span>
        </div>
    );
}
