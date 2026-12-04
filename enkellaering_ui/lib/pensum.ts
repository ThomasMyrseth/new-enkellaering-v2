import { BASE_URL } from "./CONSTS";
import { apiFetch } from "./api";
import type { Catalog, Chat, ChatMessage, ChapterResponse, ChatSummary, TaskResponse, TopicResponse, SharedChat } from "@/types/pensum";

/** Public site path for a kb ref: "s2/integrasjon/<tema>/oppgave/<id>" -> "/pensum/s2/integrasjon/<tema>/oppgave/<id>". */
export function kbHref(ref: string): string {
    const clean = ref.replace(/^kb:/, "").replace(/^\/+|\/+$/g, "");
    return clean.includes("/") ? `/pensum/${clean}` : `/pensum?fag=${clean}`;
}

export function absoluteUrl(path: string): string {
    return typeof window === "undefined" ? path : `${window.location.origin}${path}`;
}

// --- server-side fetches for the public pages (cached, revalidated hourly) -----------------

async function getPublic<T>(path: string): Promise<T | null> {
    try {
        const res = await fetch(`${BASE_URL}${path}`, { next: { revalidate: 3600 } });
        if (res.status === 404) return null;
        if (!res.ok) throw new Error(`${res.status} ${res.statusText}`);
        return (await res.json()) as T;
    } catch (err) {
        // The backend can be down at build time; render the page without data instead of failing the build.
        console.error(`Pensum fetch failed for ${path}:`, err);
        return null;
    }
}

export const fetchCatalog = () => getPublic<Catalog>("/pensum/catalog");
export const fetchChapter = (fag: string, kapittel: string) =>
    getPublic<ChapterResponse>(`/pensum/kb/${encodeURIComponent(fag)}/${encodeURIComponent(kapittel)}`);
export const fetchTopic = (fag: string, kapittel: string, tema: string) =>
    getPublic<TopicResponse>(`/pensum/kb/${encodeURIComponent(fag)}/${encodeURIComponent(kapittel)}/${encodeURIComponent(tema)}`);
export const fetchTask = (fag: string, kapittel: string, tema: string, id: string) =>
    getPublic<TaskResponse>(
        `/pensum/kb/${encodeURIComponent(fag)}/${encodeURIComponent(kapittel)}/${encodeURIComponent(tema)}/tasks/${encodeURIComponent(id)}`,
    );

/** Shared chats can be revoked at any moment: never cache them. */
export async function fetchSharedChat(token: string): Promise<SharedChat | null> {
    const res = await fetch(`${BASE_URL}/pensum/shared/${encodeURIComponent(token)}`, { cache: "no-store" });
    if (!res.ok) return null;
    return ((await res.json()) as { chat: SharedChat }).chat;
}

// --- client-side calls (logged in) ---------------------------------------------------------

export const pensumApi = {
    chapter: (fag: string, kapittel: string) => apiFetch<ChapterResponse>(`/pensum/kb/${fag}/${kapittel}`, { auth: false }),
    task: (ref: string) => {
        const [fag, kapittel, tema, , id] = ref.split("/");
        return apiFetch<TaskResponse>(`/pensum/kb/${fag}/${kapittel}/${tema}/tasks/${id}`, { auth: false });
    },
    listChats: (fag: string, kapittel: string) =>
        apiFetch<{ chats: ChatSummary[] }>(`/pensum/chats?subject=${encodeURIComponent(fag)}&chapter=${encodeURIComponent(kapittel)}`),
    getChat: (id: string) => apiFetch<{ chat: Chat }>(`/pensum/chats/${id}`),
    startChat: (fag: string, kapittel: string) =>
        apiFetch<{ chat: Chat }>("/pensum/chats", { method: "POST", body: { subject_id: fag, chapter_id: kapittel } }),
    deleteChat: (id: string) => fetchNoContent(`/pensum/chats/${id}`, "DELETE"),
    send: (id: string, content: string) =>
        apiFetch<{ message: ChatMessage }>(`/pensum/chats/${id}/messages`, { method: "POST", body: { content } }),
    share: (id: string) => apiFetch<{ share_path: string }>(`/pensum/chats/${id}/share`, { method: "POST" }),
    unshare: (id: string) => fetchNoContent(`/pensum/chats/${id}/share`, "DELETE"),
    copyShared: (token: string) => apiFetch<{ chat: Chat }>(`/pensum/shared/${token}/copy`, { method: "POST" }),
};

/** DELETE routes answer 204 with no body, which apiFetch can't parse. */
async function fetchNoContent(path: string, method: string): Promise<void> {
    const token = typeof window === "undefined" ? null : localStorage.getItem("token");
    const res = await fetch(`${BASE_URL}${path}`, { method, headers: token ? { Authorization: `Bearer ${token}` } : {} });
    if (!res.ok) {
        let message = res.statusText;
        try {
            message = (await res.json())?.error ?? message;
        } catch {
            // no JSON body
        }
        throw new Error(message);
    }
}

export const PENDING_COPY_KEY = "pensum:pendingCopy";
export const LAST_CHAPTER_KEY = "pensum:lastChapter";
