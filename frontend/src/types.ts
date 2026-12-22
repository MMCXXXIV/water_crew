export type JobStatus = "To Do" | "In Progress" | "Done"
export type Urgency = "Normal" | "Urgent"
export type Role = "ADMIN" | "WORKER"

export type User = {
    id: number
    full_name: string
    role: Role
}

export type Job = {
    id: number
    title: string
    work_type: string
    location: string
    description: string | null
    urgency: Urgency
    status: JobStatus
    assigned_worker: string
    created_at: string
    updated_at: string | null
}

export type JobComment = {
    id: number
    job_id: number
    author_name: string
    text: string
    created_at: string
}
