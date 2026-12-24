// Shapes returned by the Flask /pensum routes (server/server_routes/pensum.py).

export type SubjectBrief = {
    id: string;
    name: string;
    stage: string;
    curriculum_code: string;
    exam_code: string;
};

export type CatalogChapter = { id: string; title: string; topics: { id: string; title: string }[] };
export type CatalogSubject = SubjectBrief & { chapters: CatalogChapter[] };
export type Catalog = { stages: { stage: string; subjects: CatalogSubject[] }[] };

export type ExamSource = {
    exam: string;
    date: string;
    part: string;
    task: string;
    points: string | null;
    pdf_url: string;
    pdf_page: number;
    solution_url: string;
};

export type TaskSummary = {
    id: string;
    ref: string;
    title: string;
    kind: "eksamen" | "oving";
    level: "lett" | "middels" | "vanskelig" | null;
    source: ExamSource | null;
    preview_md: string;
    part_count: number;
};

export type TaskPart = { label: string; prompt_md: string; hint_md: string; solution_md: string };
export type TaskDetail = TaskSummary & { parts: TaskPart[]; siblings: TaskSummary[] };

export type Topic = {
    id: string;
    ref: string;
    title: string;
    intro_md: string;
    rules_md: string;
    key_points_md: string;
    /** The named rules of the topic: what a teacher ticks for a lesson. */
    rules: RuleItem[];
    tasks: TaskSummary[];
};

/** `video_url` is a YouTube explainer for the rule, or null. Older backends omit it. */
export type RuleItem = { id: string; label: string; video_url?: string | null };

/** A rule picked in «Registrer time», as sent to /upload-new-class. */
export type RulePick = { subject_id: string; chapter_id: string; topic_id: string; rule_id: string };

/** A picked rule as stored on the lesson (`classes.pensum`), with its names snapshotted from the KB. */
export type LessonRule = RulePick & { subject: string; chapter: string; topic: string; rule: string };

export type Figure = { id: string; ref: string; title: string; html_path: string };

export type ChapterResponse = {
    subject: SubjectBrief;
    chapter: { id: string; ref: string; title: string; intro_md: string; aims: string[]; topics: Topic[]; figures: Figure[] };
};

export type TopicResponse = {
    subject: SubjectBrief;
    chapter: { id: string; title: string; aims: string[]; figures: Figure[] };
    topic: Topic;
};

export type TaskResponse = {
    subject: SubjectBrief;
    chapter: { id: string; title: string };
    topic: { id: string; title: string };
    task: TaskDetail;
};

export type Attachment = { ref: string; kind: "subject" | "chapter" | "topic" | "task" | "figure"; title: string };

export type ChatMessage = {
    id: string;
    role: "user" | "assistant";
    content_md: string;
    created_at: string;
    attachments: Attachment[];
};

export type ChatSummary = {
    id: string;
    title: string;
    subject_id: string;
    chapter_id: string;
    updated_at: string;
    shared: boolean;
};

export type Chat = ChatSummary & {
    created_at: string;
    copied_from_chat_id: string | null;
    share_path: string | null;
    messages: ChatMessage[];
};

export type SharedChat = {
    title: string;
    subject_id: string;
    chapter_id: string;
    shared_by_role: "teacher" | "student";
    messages: ChatMessage[];
};
