import { BASE_URL } from "./CONSTS";
import { ApiError, apiFetch } from "./api";
import type {
    AccountKind,
    AnswerRequest,
    AnswerResult,
    ChildProgress,
    KursCatalog,
    KursCourse,
    KursLesson,
    KursProgress,
    LearnerProfile,
    LoginResponse,
    ProfilePatch,
    SelfRating,
    SignupRequest,
    SignupResponse,
    StepRequest,
    TokenAction,
    TokenInfo,
    TokenResult,
} from "@/types/kurs";

export const SITE_URL = "https://enkellaering.no";
export const CONSENT_TEXT = "Enkel Læring kan kontakte meg og foresatte om leksehjelp og privatundervisning";
/** Stored with the consent; bump it whenever CONSENT_TEXT changes. */
export const CONSENT_TEXT_VERSION = "2026-12-23";
export const SCHOOL_YEARS = ["7. trinn", "8. trinn", "9. trinn", "10. trinn", "Vg1", "Vg2", "Vg3", "Ferdig med vgs / privatist"];

// --- session (localStorage) ----------------------------------------------------------------

const KINDS_KEY = "kinds";
const KURS_TOKEN_KEY = "kurs_token";

export function readKinds(): AccountKind[] | null {
    if (typeof window === "undefined") return null;
    try {
        const v = JSON.parse(localStorage.getItem(KINDS_KEY) ?? "null");
        return Array.isArray(v) ? v : null;
    } catch {
        return null;
    }
}

/** Fired on this tab when login state changes, so mounted headers update (the "storage" event only fires in other tabs). */
export const KURS_SESSION_EVENT = "kurs-session";
const sessionChanged = () => window.dispatchEvent(new Event(KURS_SESSION_EVENT));

export const kursToken = () => (typeof window === "undefined" ? null : localStorage.getItem(KURS_TOKEN_KEY));

/** `user_id` from the learner JWT's payload (not verified here; only used to key localStorage). */
export function kursUserId(): string | null {
    const t = kursToken()?.split(".")[1];
    if (!t) return null;
    try {
        return JSON.parse(atob(t.replace(/-/g, "+").replace(/_/g, "/"))).user_id ?? null;
    } catch {
        return null;
    }
}

/** Saves what /login or /kurs/signup returned. A learner-only account's main token is its learner token. */
export function storeLogin(data: LoginResponse) {
    const kinds = data.kinds;
    if (data.token) localStorage.setItem("token", data.token);
    localStorage.setItem("isAuthenticated", "true");
    localStorage.setItem("isTeacher", "false");
    if (kinds) localStorage.setItem(KINDS_KEY, JSON.stringify(kinds));
    else localStorage.removeItem(KINDS_KEY);
    const learnerToken = data.kurs_token ?? (kinds?.includes("learner") && !kinds.includes("student_parent") ? data.token : undefined);
    if (learnerToken) localStorage.setItem(KURS_TOKEN_KEY, learnerToken);
    else localStorage.removeItem(KURS_TOKEN_KEY);
    sessionChanged();
}

export function clearKursSession() {
    localStorage.removeItem(KINDS_KEY);
    localStorage.removeItem(KURS_TOKEN_KEY);
    sessionChanged();
}

/** Ends the Firebase session too: otherwise the 401 refresh below would log the user straight back in. */
export async function logOut() {
    for (const k of ["token", "isAuthenticated", "isTeacher", "user_id", "role"]) localStorage.removeItem(k);
    clearKursSession();
    try {
        const [{ auth }, { signOut }] = await Promise.all([import("@/app/auth/firebase"), import("firebase/auth")]);
        await signOut(auth);
    } catch {
        // not signed in to Firebase
    }
}

/**
 * Where /login sends an account. Parents (and old backends without `kinds`) land on /min-side exactly as before.
 * null: a teacher-only account, which logs in on /login-laerer.
 */
/** The lesson to return to after login or signup: `?neste=/kurs/...`. Only same-site /kurs slugs, never an open redirect. */
export function returnPath(): string | null {
    if (typeof window === "undefined") return null;
    const p = new URLSearchParams(window.location.search).get("neste");
    return p && /^\/kurs\/[a-z0-9-]+(\/[a-z0-9-]+)*$/.test(p) ? p : null;
}

export function landingFor(kinds: AccountKind[] | undefined): string | null {
    if (!kinds || kinds.includes("student_parent")) return "/min-side";
    if (kinds.includes("learner")) return "/kurs";
    return null;
}

export async function postLogin(idToken: string): Promise<LoginResponse> {
    const res = await fetch(`${BASE_URL}/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ id_token: idToken }),
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new ApiError(data?.error ?? res.statusText, res.status);
    return data as LoginResponse;
}

/** Our JWT lasts an hour; the Firebase session lasts longer. Get a fresh JWT from /login. */
async function refreshLogin(): Promise<boolean> {
    try {
        const { auth } = await import("@/app/auth/firebase");
        await auth.authStateReady();
        if (!auth.currentUser) return false;
        storeLogin(await postLogin(await auth.currentUser.getIdToken(true)));
        return !!kursToken();
    } catch {
        return false;
    }
}

type Opts = { method?: string; body?: unknown };

/** apiFetch with the learner token. On a 401: refresh the Firebase id token, POST /login again, retry once. */
async function kursFetch<T>(path: string, opts: Opts = {}): Promise<T> {
    try {
        return await apiFetch<T>(path, { ...opts, token: kursToken() });
    } catch (err) {
        if (err instanceof ApiError && err.status === 401 && (await refreshLogin())) {
            return apiFetch<T>(path, { ...opts, token: kursToken() });
        }
        throw err;
    }
}

const seg = (...parts: string[]) => parts.map(encodeURIComponent).join("/");

export const kursApi = {
    signup: (body: SignupRequest) => apiFetch<SignupResponse>("/kurs/signup", { method: "POST", body, auth: false }),
    me: () => kursFetch<LearnerProfile>("/kurs/me"),
    updateMe: (patch: ProfilePatch) => kursFetch<LearnerProfile>("/kurs/me", { method: "PATCH", body: patch }),
    deleteMe: () => kursFetch<void>("/kurs/me", { method: "DELETE" }),
    /** Parent route: uses the parent's main token. */
    children: () => apiFetch<{ children: ChildProgress[] }>("/kurs/children"),
    tokenInfo: (token: string) => apiFetch<TokenInfo>(`/kurs/token/${encodeURIComponent(token)}`, { auth: false }),
    useToken: (token: string, action: TokenAction, tutoredChildName?: string) =>
        apiFetch<TokenResult>(`/kurs/token/${encodeURIComponent(token)}`, {
            method: "POST",
            body: tutoredChildName ? { action, tutored_child_name: tutoredChildName } : { action },
            auth: false,
        }),

    catalog: () => kursFetch<KursCatalog>("/kurs/catalog"),
    course: (fag: string) => kursFetch<KursCourse>(`/kurs/${seg(fag)}`),
    lesson: (fag: string, kapittel: string, tema: string) => kursFetch<KursLesson>(`/kurs/${seg(fag, kapittel, tema)}`),
    answer: (body: AnswerRequest) => kursFetch<AnswerResult>("/kurs/answer", { method: "POST", body }),
    selfRating: (ref: string, part: string, rating: SelfRating) =>
        kursFetch<void>("/kurs/self-rating", { method: "POST", body: { ref, part, rating } }),
    /** 204. Callers ignore a failure: the step is also kept in localStorage. */
    step: (body: StepRequest) => kursFetch<void>("/kurs/step", { method: "POST", body }),
    progress: () => kursFetch<KursProgress>("/kurs/progress"),
};

/** Text for a failed /kurs call. The practice routes may not exist yet: say so instead of a generic error. */
export function kursErrorText(err: unknown): string {
    if (err instanceof ApiError) {
        if (err.message === "pending_parent") return "Venter på samtykke fra foresatt. Du kan se videoer og regler nå. Øving med lagret fremgang åpner når foresatt har bekreftet.";
        if (err.status === 404) return "Denne delen av kurset er ikke åpnet ennå. Prøv igjen senere.";
        if (err.status === 429) return "Du har sjekket mange svar på kort tid. Vent et minutt og prøv igjen.";
        if (err.status === 401 || err.status === 403) return "Du er logget ut. Logg inn igjen for å fortsette.";
    }
    return "Noe gikk galt. Prøv igjen om litt.";
}

// --- display helpers -----------------------------------------------------------------------

/** Subject id -> short name: "1t" -> "1T", "10-trinn" -> "10. trinn". */
export const subjectLabel = (id: string) => (id.endsWith("-trinn") ? `${id.split("-")[0]}. trinn` : id.toUpperCase());

/** "Matematikk 1T" -> "1T". */
export const shortName = (name: string) => name.replace(/^Matematikk\s+/, "");

export function stageLabel(stage: string): string {
    if (stage.startsWith("VG")) return "Videregående";
    return stage === "7. trinn" ? "Barneskole" : "Ungdomsskole";
}

/** youtube.com/watch?v=<id>[&t=<n>s] or youtu.be/<id>[?t=<n>] -> id and start second. */
export function parseYoutube(url: string): { id: string; start: number } | null {
    const m = url.match(/(?:v=|youtu\.be\/)([A-Za-z0-9_-]{11})/);
    if (!m) return null;
    const t = url.match(/[?&]t=(\d+)s?/);
    return { id: m[1], start: t ? Number(t[1]) : 0 };
}

/** With the IFrame API on (`enablejsapi`, `origin`), so the page hears when the video ends. Call it in the browser only. */
export const embedUrl = (id: string, start: number) =>
    `https://www.youtube-nocookie.com/embed/${id}?start=${start}&rel=0&enablejsapi=1&origin=${encodeURIComponent(window.location.origin)}`;

export const clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;

export function daysAgo(iso: string): string {
    const d = Math.floor((Date.now() - new Date(iso).getTime()) / 86_400_000);
    return d <= 0 ? "i dag" : d === 1 ? "i går" : `for ${d} dager siden`;
}

/** "Sist øvd for 12 dager siden" or "4 av 10 riktige sist". */
export const repeatReason = (r: { mastery: number; last_practised_at: string; correct_last: number; checked_last: number }) =>
    r.mastery < 50 ? `${r.correct_last} av ${r.checked_last} riktige sist` : `Sist øvd ${daysAgo(r.last_practised_at)}`;

/** Topic ref "1t/kap/tema" -> lesson path. */
export const lessonHref = (ref: string) => `/kurs/${ref.split("/").slice(0, 3).join("/")}`;
