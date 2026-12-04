import Link from "next/link";

import { PublicCard, PublicShell } from "@/components/pensum/PublicShell";

/** Shown when a share link is wrong or the owner has stopped sharing. */
export default function SharedChatNotFound() {
    return (
        <PublicShell crumbs={[{ label: "Pensumhjelp", href: "/pensum" }, { label: "Delt chat" }]}>
            <PublicCard>
                <div className="flex flex-col gap-2">
                    <h1 className="text-2xl font-semibold tracking-tight">Lenken virker ikke lenger</h1>
                    <p className="text-stone-700 dark:text-stone-300">
                        Chatten er ikke delt lenger, eller lenken er feil. Spør den som delte den om en ny lenke.
                    </p>
                    <Link href="/pensum" className="inline-flex items-center font-medium text-amber-800 underline underline-offset-2 dark:text-amber-300 max-lg:min-h-10">
                        Gå til Pensumhjelp
                    </Link>
                </div>
            </PublicCard>
        </PublicShell>
    );
}
