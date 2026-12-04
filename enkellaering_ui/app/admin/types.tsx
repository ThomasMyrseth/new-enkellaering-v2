import type { LessonRule } from "@/types/pensum";


export type Student = {
    user_id: string,
    firstname_parent: string,
    lastname_parent: string,
    email_parent: string,
    phone_parent: string,

    firstname_student: string,
    lastname_student: string,
    phone_student: string,

    main_subjects: string,
    address: string,
    postal_code: string,
    has_physical_tutoring: boolean,
    created_at: string,
    additional_comments: string,
    your_teacher: string

    est_hours_per_week : number
    status : 'active' | 'inactive' | 'frozen'
    status_changed_at : string | null
    notes :string
    discount? :number
}

export type Teacher = {
    user_id: string;
    firstname: string;
    lastname: string;
    email: string;
    phone: string;
    address: string;
    postal_code: string;
    location :string;
    hourly_pay: string;
    status: 'active' | 'resigned' | 'frozen';
    additional_comments: string | null;
    created_at: string;
    admin: boolean;
    status_changed_at: string | null;
    wants_more_students :boolean;
    notes :string;
    digital_tutouring :boolean;
    physical_tutouring :boolean;
    available_for_help?: boolean; // For gratis leksehjelp feature
}


export type TeacherJoinStudent = {
    //teacherStudent
    row_id: string;
    teacher_user_id: string;
    student_user_id: string;
    teacher_accepted_student: boolean;
    physical_or_digital: boolean | null;
    preferred_location: string;
    created_at: string; // Row created at
    hidden: boolean;
    order_comments: string | null;
  
    // Student info
    user_id_1: string; // student user id
    firstname_parent: string;
    lastname_parent: string;
    email_parent: string;
    phone_parent: string;
    firstname_student: string;
    lastname_student: string;
    phone_student: string;
    address: string;
    postal_code: string;
    main_subjects: string;
    has_physical_tutoring: boolean | null;
    additional_comments: string;
    est_hours_per_week: number;
    your_teacher: string;
    status: 'active' | 'inactive' | 'frozen';
    wants_more_students: boolean;
    notes: string | null;

    // Teacher info
    user_id: string; // teacher user id
    firstname: string;
    lastname: string;
    email: string;
    phone: string;
    address_1: string;
    postal_code_1: string;
    hourly_pay: string;
    additional_comments_1: string;
    created_at_1: string;
    admin: boolean;
    teacher_status: 'active' | 'resigned' | 'frozen';
    teacher_status_changed_at: string | null;
    wants_more_students_1: boolean | null;
    location: string;
    digital_tutouring: boolean | null;
    physical_tutouring: boolean | null;
}

export type Review = {
    id :string; //id of the review
    teacher_user_id :string; //teacher user id
    student_user_id :string; //the one leaving the revie
    student_name :string //the name to be displayed
    created_at :string;
    rating :number //1-5
    comment :string;
}

export type Classes = {
    teacher_user_id :string;
    student_user_id :string;
    created_at: string;
    started_at: string;
    ended_at: string;
    comment: string;
    paid_teacher: boolean;
    invoiced_student: boolean;
    paid_teacher_at :string;
    invoiced_student_at :string;
    class_id :string;
    was_canselled :boolean;
    groupclass :boolean;
    number_of_students :number | null;
    /** What the lesson covered (ticked by the teacher). null for older lessons. */
    pensum? : LessonRule[] | null;
    students? : {
        discount? :number
    }
};

export type ClassesJoinTeacher = {
    // Fields from the Classes table
    teacher_user_id: string;
    student_user_id: string;
    created_at: string; // e.g. when the class was created
    started_at: string;
    ended_at: string;
    comment: string;
    paid_teacher: boolean;
    invoiced_student: boolean;
    paid_teacher_at: string | null;
    invoiced_student_at: string | null;
    class_id: string;
    was_canselled: boolean;
    groupclass :boolean;
    number_of_students :number | null;
    pensum?: LessonRule[] | null;

    // Fields from the Teacher table
    // Note: In your join result, "user_id" is the teacher id (same as teacher_user_id)
    user_id: string;
    firstname: string;
    lastname: string;
    email: string;
    phone: string;
    address: string;
    postal_code: string;
    location: string;
    hourly_pay: string;
    status: 'active' | 'resigned' | 'frozen';
    additional_comments: string | null;
    // Renamed teacher's creation date to avoid conflict with the class's created_at
    created_at_1: string;
    admin: boolean;
    status_changed_at: string | null;
    wants_more_students: boolean;
    notes?: string;
    digital_tutouring: boolean | null;
    physical_tutouring: boolean;
  
    // Additional field from the join
    was_cancelles: boolean | null;
};

export type NewStudent = {
    phone :string;
    created_at: string;
    preffered_teacher :string;
    has_called :boolean;
    called_at :string;
    has_answered: boolean;
    answered_at: string;
    from_referal: boolean;
    referee_phone: string;
    has_assigned_teacher: boolean;
    assigned_teacher_user_id: string | null;
    assigned_teacher_at: string;
    has_finished_onboarding: boolean;
    finished_onboarding_at: string;
    comments: string;
    paid_referee: boolean;
    paid_referee_at: string;
    referee_name: string;
    referee_account_number :string | null
    new_student_id: string;
    has_physical_tutoring: boolean | null
    hidden : boolean | null
    meta: { source: string; group?: string | null } | null
}

export type StudentsWithoutTeacher = {
    row_id: string;
    teacher_user_id: string;
    student_user_id: string;
    teacher_accepted_student: boolean | null;
    physical_or_digital: boolean | null;
    preferred_location: string | null;
    created_at: string; // ISO string
    hidden: boolean | null;
    order_comments: string | null;
  
    // Student info
    user_id: string;
    created_at_1: string;
    firstname_parent: string;
    lastname_parent: string;
    email_parent: string;
    phone_parent: string;
    firstname_student: string;
    lastname_student: string;
    phone_student: string;
    address: string;
    postal_code: string;
    main_subjects: string;
    has_physical_tutoring: boolean;
    additional_comments: string;
    est_hours_per_week: number;
    your_teacher: string;
    status: 'active' | 'inactive' | 'frozen';
    wants_more_students: boolean | null;
    notes: string;

    // Teacher info
    user_id_1: string;
    firstname: string;
    lastname: string;
    email: string;
    phone: string;
    address_1: string;
    postal_code_1: string;
    hourly_pay: string;
    additional_comments_1: string;
    created_at_2: string;
    admin: boolean;
    teacher_status: 'active' | 'resigned' | 'frozen';
    teacher_status_changed_at: string | null;
    wants_more_students_1: boolean;
    location: string | null;
    digital_tutouring: boolean | null;
    physical_tutouring: boolean | null;
}

export type LTVDistributionBucket = {
    rangeLabel: string; // e.g., "0-1000", "1000-2000", "100000+"
    activeCount: number;
    churnedCount: number;
    rangeStart: number;
    rangeEnd: number | null; // null for the final bucket (100000+)
};

export type MonthlyRevenue = {
    month: string; // e.g., "2025-01", "2025-02"
    revenue: number;
    profit: number;
};

export type TeacherRevenue = {
    teacherId: string;
    teacherName: string;
    revenue: number;
    classCount: number;
    totalHours: number;
};

export type LocationRevenue = {
    location: string;
    revenue: number;
    classCount: number;
};

export type AnalyticsDashboard = {
    // YTD Metrics
    totalRevenueYTD: number;
    totalProfitYTD: number;
    activeStudentsCount: number;
    activeTeachersCount: number;
    averageHourlyMargin: number;
    averageLTVPerStudent: number;
    churnRate: number;
    classesThisWeek: number;
    classesOneMonthAgoWeek: number;

    // Distributions and Breakdowns
    ltvDistribution: LTVDistributionBucket[];
    revenueByMonth: MonthlyRevenue[];
    revenueByTeacher: TeacherRevenue[];
    revenueByLocation: LocationRevenue[];
};

export type Task = {
    id: number;
    created_at: string;
    title: string;
    description: string;
    status: string;
    type: string;
    completed: boolean;
    completed_at: string | null;
    notes: string | null;
    student_data?: Student;
    teachers_data?: Teacher[];
    teacher_data?: Teacher;
};

export type AvailableSubject = {
    id :number;
    teacher_user_id :string;
    subject :string;
    created_at :string;
    teacher?: Teacher;
};

// ============================================================================
// GRATIS LEKSEHJELP (FREE HOMEWORK HELP) TYPES
// ============================================================================

export type TeacherHelpConfig = {
  available_for_help: boolean
  updated_at: string // ISO timestamp
}

export type TeacherWithHelpConfig = {
  user_id: string
  firstname: string
  lastname: string
  teacher_help_config: TeacherHelpConfig | null
}

export type HelpSession = {
    session_id: string;
    teacher_user_id: string;
    recurring: boolean; // If true, repeats weekly. If false, one-time session.
    day_of_week: number | null; // 0=Monday, 6=Sunday (for recurring sessions only)
    start_time: string; //timestampZ
    end_time: string; //timestampZ
    is_active: boolean;
    created_at: string;
    created_by_user_id: string;
    zoom_link: string; // Zoom link for this specific session
    teachers?: {
        firstname: string;
        lastname: string;
    };
    queue_count?: number;
    teacher_firstname?: string;
    teacher_lastname?: string;
    zoom_join_link?: string;
};

export type HelpQueueEntry = {
    queue_id: string;
    student_name: string;
    student_email: string | null;
    student_phone: string | null;
    subject: string;
    description: string | null;
    preferred_teacher_id: string | null;
    assigned_session_id: string | null;
    status: 'waiting' | 'admitted' | 'completed' | 'no_show';
    position: number | null;
    created_at: string;
    admitted_at: string | null;
    completed_at: string | null;
};