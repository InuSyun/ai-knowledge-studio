export type SummaryMode ="short" | "detailed"

type SummaryRequest = {
    text: string
    mode: SummaryMode
}

export type SummaryResponse = {
    summary: string
    mode: SummaryMode
    provider: string
}

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? '').replace(/\/+$/, '')

export async function requestSummary(
    input: SummaryRequest,
): Promise<SummaryResponse> {
    const response = await fetch(`${apiBaseUrl}/api/v1/summaries`, {
        method: 'POST', 
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(input),
    }).catch(() => {
        throw new Error('サーバーに接続できません。')
    })

    if (!response.ok) {
        const data = await response.json().catch(() => null)
        throw new Error(
            data?.error?.message ?? 
            `要約APIから正常な応答を受け取れませんでした（HTTP ${response.status}）。`)
    }

    return response.json()    
}