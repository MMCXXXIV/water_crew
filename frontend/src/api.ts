const URL = import.meta.env.VITE_API_URL
export const STORAGE_KEY = "water_crew_user_id"

export async function apiRequest<T>(path: string, options: RequestInit = {}): Promise<T> {
    const userId = localStorage.getItem(STORAGE_KEY)

    const headers: Record<string, string> = {
        "Content-Type": "application/json",
    }

    if (userId != null) {
        headers["x-user-id"] = userId
    }

    const mergedOptions: RequestInit = {
        ...options,
        headers: {
            ...headers,
            ...options.headers
        }
    }

    const response = await fetch(`${URL}/${path}`, mergedOptions)
    const data = await response.json()
    if (!response.ok) {
        throw new Error(`${data.detail || "Request failed"}`)
    }

    return data as T
}
