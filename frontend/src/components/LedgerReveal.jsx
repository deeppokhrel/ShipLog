import { useEffect, useState } from 'react'

// Example commit -> summary pairs, cycled through to demonstrate the
// product's actual value before the user has even logged in.
const EXAMPLES = [
  {
    raw: 'fix: null ptr in auth mw when token expired mid-req',
    plain: 'Fixed a crash that could happen if your session expired at just the wrong moment.',
  },
  {
    raw: 'refactor(billing): extract invoice calc into svc, add tests',
    plain: 'Reworked how invoices are calculated — more reliable, better tested.',
  },
  {
    raw: 'feat: add csv export to admin dash w/ date range picker',
    plain: 'Admins can now export data to CSV for any date range.',
  },
]

const TYPE_SPEED_MS = 28
const HOLD_RAW_MS = 500
const HOLD_PLAIN_MS = 2200

export default function LedgerReveal() {
  const [exampleIndex, setExampleIndex] = useState(0)
  const [typedRaw, setTypedRaw] = useState('')
  const [showPlain, setShowPlain] = useState(false)

  useEffect(() => {
    const example = EXAMPLES[exampleIndex]
    let charIndex = 0
    setTypedRaw('')
    setShowPlain(false)

    // Type the raw commit message out one character at a time.
    const typeInterval = setInterval(() => {
      charIndex += 1
      setTypedRaw(example.raw.slice(0, charIndex))
      if (charIndex >= example.raw.length) {
        clearInterval(typeInterval)
      }
    }, TYPE_SPEED_MS)

    return () => clearInterval(typeInterval)
  }, [exampleIndex])

  useEffect(() => {
    const example = EXAMPLES[exampleIndex]
    const typingDuration = example.raw.length * TYPE_SPEED_MS

    // After typing finishes, wait a beat, then reveal the plain-English
    // version. After that's been visible a while, move to the next example.
    const revealTimer = setTimeout(() => setShowPlain(true), typingDuration + HOLD_RAW_MS)
    const nextTimer = setTimeout(
      () => setExampleIndex((i) => (i + 1) % EXAMPLES.length),
      typingDuration + HOLD_RAW_MS + HOLD_PLAIN_MS,
    )

    return () => {
      clearTimeout(revealTimer)
      clearTimeout(nextTimer)
    }
  }, [exampleIndex])

  return (
    <div className="ledger-reveal">
      <div className="ledger-reveal__raw">
        <span className="ledger-reveal__sha">a4f9c1e</span>
        <span>{typedRaw}</span>
        <span className="ledger-reveal__cursor" aria-hidden="true" />
      </div>
      <div className={`ledger-reveal__arrow ${showPlain ? 'is-visible' : ''}`} aria-hidden="true">
        ↓
      </div>
      <div className={`ledger-reveal__plain ${showPlain ? 'is-visible' : ''}`}>
        {EXAMPLES[exampleIndex].plain}
      </div>
    </div>
  )
}