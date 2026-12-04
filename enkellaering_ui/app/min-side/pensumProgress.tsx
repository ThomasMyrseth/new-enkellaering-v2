"use client"

import { Skeleton } from "@/components/ui/skeleton";
import { PensumProgressOverview } from "@/components/pensum/PensumProgressOverview";
import { useClassesForStudent } from "@/hooks/use-classes-for-student";

/** «Dette har vi jobbet med så langt» for the logged-in student (parent account), from their lessons. */
export function StudentPensumProgress() {
    // Same GET as PreviousClasses; cheap, and keeps that component unchanged.
    const [classes, loading] = useClassesForStudent();
    if (loading) return <Skeleton className="h-40 w-full" />;
    return <PensumProgressOverview lessons={classes} />;
}
