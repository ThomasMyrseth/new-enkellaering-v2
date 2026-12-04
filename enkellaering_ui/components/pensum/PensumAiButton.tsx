"use client";

import Link from "next/link";
import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { Sparkles } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { PENDING_COPY_KEY } from "@/lib/pensum";

/** The way into Pensumhjelp from Min side (both roles). */
export function PensumAiButton() {
    const router = useRouter();

    // A "Fortsett i egen chat" started before login lands here after login; the copy is finished on /min-side/ai.
    useEffect(() => {
        try {
            if (localStorage.getItem(PENDING_COPY_KEY)) router.replace("/min-side/ai");
        } catch {
            // storage blocked: nothing pending to finish
        }
    }, [router]);

    return (
        <div className="flex w-full flex-col gap-3 rounded-lg bg-white p-4 dark:bg-stone-950 sm:flex-row sm:items-center sm:justify-between sm:p-6">
            <div className="flex flex-col gap-1">
                <div className="flex items-center gap-2">
                    <h2 className="text-xl font-semibold tracking-tight">Pensumhjelp</h2>
                    <Badge className="bg-yellow-400 text-yellow-950 hover:bg-yellow-400">KI · beta</Badge>
                </div>
                <p className="text-sm text-stone-600 dark:text-stone-400">
                    Se hva som er pensum i hvert kapittel, med regler, eksamensoppgaver og øving, og still spørsmål til KI-en.
                </p>
            </div>
            <Button asChild variant="secondary" className="h-11 shrink-0 bg-yellow-400 text-yellow-950 hover:bg-yellow-300">
                <Link href="/min-side/ai">
                    <Sparkles /> Åpne Pensumhjelp
                </Link>
            </Button>
        </div>
    );
}
