"use client"
import { TeacherStudent } from "@/types/teacher-student";
import { useFetch } from "./use-fetch";

// Admins get every link; a teacher gets only their own families.
export function useTeacherStudent() {
    return useFetch<TeacherStudent[]>("/get-teacher-student", (json) => json.teacher_student ?? [], []);
}
