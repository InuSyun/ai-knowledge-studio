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

export async function requestSummary(
    input: SummaryRequest,
): Promise<SummaryResponse> {
    const response = await fetch('/api/v1/summaries', {
        method: 'POST', 
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(input),
    })

    if (!response.ok) {
        const data = await response.json().catch(() => null)
        throw new Error(data?.error?.message ?? `要約に失敗しました（${response.status}）。`)
    }

    return response.json()    
}