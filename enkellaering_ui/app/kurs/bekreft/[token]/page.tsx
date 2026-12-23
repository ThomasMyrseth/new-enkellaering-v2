import type { Metadata } from "next";

import { ConfirmToken } from "@/components/kurs/ConfirmToken";
import { KursShell } from "@/components/kurs/ui";

export const metadata: Metadata = { title: "Bekreft | Enkel Læring Kurs", robots: { index: false } };

export default async function ConfirmPage({ params }: { params: Promise<{ token: string }> }) {
    const { token } = await params;
    return (
        <KursShell narrow>
            <ConfirmToken token={token} />
        </KursShell>
    );
}
