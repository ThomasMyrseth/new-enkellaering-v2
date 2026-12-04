import Link from "next/link";

export type Crumb = { label: string; href?: string };

/** Frame for the public /pensum pages: breadcrumbs plus a centred column. */
export function PublicShell({ crumbs, children, wide = false }: { crumbs: Crumb[]; children: React.ReactNode; wide?: boolean }) {
    return (
        <main className="min-h-screen w-full min-w-0 bg-slate-200 px-4 pb-16 pt-6 dark:bg-slate-900">
            <div className={`mx-auto flex w-full flex-col gap-4 ${wide ? "max-w-7xl" : "max-w-4xl"}`}>
                <nav aria-label="Brødsmuler" className="flex flex-wrap items-center gap-1.5 text-sm text-stone-600 dark:text-stone-400">
                    {crumbs.map((c, i) => (
                        <span key={`${c.label}-${i}`} className="flex items-center gap-1.5">
                            {i > 0 && <span aria-hidden>›</span>}
                            {c.href ? (
                                <Link href={c.href} className="inline-flex items-center underline-offset-2 hover:underline max-lg:min-h-10">
                                    {c.label}
                                </Link>
                            ) : (
                                <span aria-current="page" className="text-stone-900 dark:text-stone-100">
                                    {c.label}
                                </span>
                            )}
                        </span>
                    ))}
                </nav>
                {children}
            </div>
        </main>
    );
}

export function PublicCard({ children }: { children: React.ReactNode }) {
    return (
        <div className="rounded-lg border border-stone-200 bg-white p-5 shadow-sm dark:border-stone-800 dark:bg-stone-950 sm:p-7">{children}</div>
    );
}

export function UnavailableNotice() {
    return (
        <PublicCard>
            <p className="text-stone-700 dark:text-stone-300">Pensumhjelp er ikke tilgjengelig akkurat nå. Prøv igjen om litt.</p>
        </PublicCard>
    );
}
