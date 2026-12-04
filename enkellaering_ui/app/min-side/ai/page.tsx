"use client"

import { PensumAssistant } from "@/components/pensum/PensumAssistant";

/** Full-screen Pensumhjelp, opened from Min side (both roles). The root layout hides the site sidebar on this path. */
export default function PensumAiPage() {
    return (
        <>
            {/* React 19 hoists this into <head>; the root layout's next/head title does nothing in the app router. */}
            <title>Pensumhjelp | Enkel Læring</title>
            <PensumAssistant />
        </>
    );
}
