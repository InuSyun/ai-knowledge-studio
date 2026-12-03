import { useState, type SubmitEvent } from "react"
import { requestSummary, type SummaryMode, type SummaryResponse } from "./api/summary"

function App() {
  const [text, setText] = useState('')
  const [mode, setMode] = useState<SummaryMode>("short")
  const [result, setResult] = useState<SummaryResponse | null>(null)
  const [error, setError] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)

  async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault()
    setError('')
    setResult(null)

    const trimmedText = text.trim()

    if (trimmedText.length === 0) {
      setError('要約する文章を入力してください。')
      return
    }

    if (Array.from(trimmedText).length > 5000) {
      setError('文章は5,000文字以内で入力してください。')
      return
    }

    setIsSubmitting(true)

    try {
      const response = await requestSummary({ text: trimmedText, mode })
      setResult(response)
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : '要約に失敗しました。')
    } finally {
      setIsSubmitting(false)
    }
    console.info({ mode, characters: text.length })
  }

  return (
    <main>
      <h1>AI Knowledge Studio</h1>

      <form onSubmit={handleSubmit}>
        <div>
          <label htmlFor='summary-text'>要約する文</label>
          <div>
            <textarea
              id="summary-text"
              name="text"
              rows={6}
              value={text}
              onChange={(event) => setText(event.currentTarget.value)}
            />
          </div>
        </div>

        <div>
          <label htmlFor="summary-mode">要約モード</label>
          <select
            id="summary-mode"
            name="mode"
            value={mode}
            onChange={(event) => setMode(event.currentTarget.value as SummaryMode)}
          >
            <option value="short">短い要約</option>
            <option value="detailed">詳しい要約</option>
          </select>
        </div>

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? '要約中…' : '分析する'}
        </button>
      </form>

      <section aria-labelledby="summary-heading">
        <h2 id="summary-heading">要約結果</h2>
        {error && <p role="alert">{error}</p>}

        {result && (
          <>
            <p style={{ whiteSpace: 'pre-wrap'}}>{result.summary}</p>
            <p>Provider: {result.provider}</p>
            {result.provider === 'mock' && (
              <p>これはデモ応答であり、AIが生成した要約ではありません。</p>
            )}
          </>
        )}
      </section>
    </main>
  )
}

export default App
