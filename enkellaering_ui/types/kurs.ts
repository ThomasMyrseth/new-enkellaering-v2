// Shapes of the /kurs routes (server/server_routes/kurs.py). The full contract is docs/kurs-api-contract.md.
import type { ExamSource } from "@/types/pensum";

export type AccountKind = "learner" | "student_parent" | "teacher";

/** POST /login. `kinds` and `kurs_token` are new; an old backend sends neither. */
export type LoginResponse = {
    message?: string;
    user_id: string;
    token?: string;
    kinds?: AccountKind[];
    /** Learner-kind token, sent only when the uid is a learner and also something else (the main `token` is then the parent's). */
    kurs_token?: string;
};

export type LearnerStatus = "active" | "pending_parent";

// --- accounts ------------------------------------------------------------------------------

export type SignupRequest = {
    id_token: string;
    firstname_student: string;
    lastname_student: string;
    phone_student: string | null;
    birth_year: number;
    school_year: string;
    subjects: string[];
    self_managed: boolean;
    firstname_parent: string;
    lastname_parent: string;
    email_parent: string;
    phone_parent: string | null;
    contact_consent: true;
    consent_text_version: string;
};

export type SignupResponse = { user_id: string; token: string; status: LearnerStatus; kinds: AccountKind[] };

export type LearnerProfile = {
    user_id: string;
    created_at: string;
    firstname_student: string;
    lastname_student: string;
    email_student: string;
    phone_student: string | null;
    birth_year: number;
    school_year: string;
    subjects: string[];
    self_managed: boolean;
    firstname_parent: string | null;
    lastname_parent: string | null;
    email_parent: string | null;
    phone_parent: string | null;
    status: LearnerStatus;
    linked: boolean;
    marketing_consent_at: string | null;
};

export type ProfilePatch = Partial<Pick<LearnerProfile, "firstname_student" | "lastname_student" | "phone_student" | "school_year" | "subjects">>;

export type ChildProgress = {
    learner_id: string;
    firstname_student: string;
    last_active_at: string | null;
    sessions_7d: number;
    subjects: { id: string; progress: number }[];
    needs_review: RepeatItem[];
};

export type TokenPurpose = "parent_consent" | "parent_link" | "parent_info";
export type TokenInfo = { purpose: TokenPurpose; first_name: string | null; valid: boolean };
export type TokenAction = "confirm" | "decline";
export type TokenResult = { done: true; purpose: TokenPurpose; result: "confirmed" | "declined" | "deleted" };

// --- practice ------------------------------------------------------------------------------

/** 0–100. Mastery = share correct of the last 10 checked answers in a topic. */
export type Percent = number;

export type ContinueRef = { ref: string; title: string; item_label: string | null };

export type RepeatItem = {
    ref: string; // topic ref "1t/<kapittel>/<tema>"
    title: string;
    mastery: Percent;
    last_practised_at: string;
    correct_last: number;
    checked_last: number;
};

export type SubjectProgress = { id: string; progress: Percent; topics_started: number; topics_total: number };

export type KursCatalog = { subjects: SubjectProgress[]; continue: ContinueRef | null };

export type TopicProgress = { mastery: Percent | null; last_practised_at: string | null };

export type KursCourse = {
    subject_id: string;
    progress: Percent;
    continue: ContinueRef | null;
    /** Keyed by topic ref "1t/<kapittel>/<tema>". Topics not practised yet may be missing. */
    topics: Record<string, TopicProgress>;
    repeat: RepeatItem[];
};

export type AnswerKind = "tall" | "uttrykk" | "løsninger" | "tekst";
/** One `##### Svar` line, without its value. `count`: number of solutions, for `løsninger`. `label`: "x", "y", "VA" … when the line names one. */
export type AnswerSpec = { kind: AnswerKind; count?: number; form?: "faktorisert"; label?: string | null };

export type KursPart = {
    label: string;
    prompt_md: string;
    hint_md: string;
    answers: AnswerSpec[];
    /** Needs CAS/GeoGebra/regneark: left out of Del 2 sets (2027 format). */
    digital_tool?: boolean;
    /** The learner's newest 2 `svar` rows, newest first. Missing on an old backend. */
    results?: ResultRow[];
    /** The newest self-rating (DB value), or null. */
    rating?: RatingRow | null;
    /** Only once earned (a non-wrong row, or 2 rows all-time). */
    solution_md?: string;
};

/** One answer row of the learner's, from the lesson. `picked`: the shown option position (mc only). */
/** `answer`: the learner's own typed lines (svar only), for prefilling the input after a reload. */
export type ResultRow = { status: AnswerStatus; at: string; picked?: number; answer?: string[] | null };
export type RatingRow = { value: string; at: string };

export type KursTask = {
    id: string;
    ref: string;
    title: string;
    kind: "eksamen" | "oving";
    level: "lett" | "middels" | "vanskelig" | null;
    source: ExamSource | null;
    rule_ids: string[];
    parts: KursPart[];
};

export type McQuestion = {
    id: string;
    ref: string;
    rule_ids: string[];
    stem_md: string;
    options: { text_md: string }[];
    /** The learner's newest 2 `mc` rows, newest first. Missing on an old backend. */
    answers?: ResultRow[];
    /** Only when `answers` is not empty. */
    correct_option?: number;
    explanation_md?: string;
};

export type KursVideo = { rule_id: string; label: string; youtube_id: string; start_s: number };

export type KursLesson = {
    topic_ref: string;
    mastery: Percent | null;
    /** Server time (ISO) when the lesson was built. Missing on an old backend. */
    now?: string;
    rules: { id: string; label: string; video_seen?: boolean; rule_read?: boolean }[];
    videos: KursVideo[];
    mc: McQuestion[];
    tasks: KursTask[];
};

export type AnswerStatus = "correct" | "wrong" | "unchecked";

export type AnswerRequest =
    | { ref: string; part: null; kind: "mc"; answer: string }
    | { ref: string; part: string; kind: "svar"; answer: string[] };

export type AnswerResult = {
    status: AnswerStatus;
    feedback: string;
    /** mc: the explanation for the option picked. */
    explanation_md?: string;
    /** mc: index of the correct option. */
    correct_option?: number;
    /** svar: the worked solution. */
    solution_md?: string;
};

export type SelfRating = "ok" | "partly" | "no";

/** POST /kurs/step: a rule's video seen or the rule read. `ref`: "<fag>/<kap>/<tema>/regel/<rule-id>". */
export type StepRequest = { kind: "video" | "rule"; ref: string };

export type Activity = { at: string; kind: "mc" | "svar" | "self" | "video" | "rule"; ref: string; title: string; label: string; result: string };

export type KursProgress = { subjects: SubjectProgress[]; repeat: RepeatItem[]; recent: Activity[]; continue: ContinueRef | null };
