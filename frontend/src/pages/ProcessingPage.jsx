import { useEffect, useState } from 'react'
import axios from 'axios'
import './ProcessingPage.css'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const STEPS = [
  { id: 'upload',   label: 'Uploading your dataset...',              icon: '📤', duration: 600  },
  { id: 'scan',     label: 'Scanning column names...',               icon: '🔍', duration: 900  },
  { id: 'detect',   label: 'Detecting Indian proxy variables...',    icon: '🧠', duration: 1200 },
  { id: 'lookup',   label: 'Running surname & pincode lookups...',   icon: '📚', duration: 800  },
  { id: 'calc',     label: 'Calculating bias scores per group...',   icon: '📊', duration: 700  },
  { id: 'gemini',   label: 'Generating Gemini AI report...',         icon: '✨', duration: 900  },
  { id: 'complete', label: 'Report ready!',                          icon: '✅', duration: 400  },
]

export default function ProcessingPage({ file, domain, onComplete, onError }) {
  const [currentStep, setCurrentStep] = useState(0)
  const [apiDone, setApiDone] = useState(false)
  const [apiResult, setApiResult] = useState(null)
  const [apiError, setApiError] = useState(null)

  // ── Fire API request immediately ──────────────────────────────────
  useEffect(() => {
    const formData = new FormData()
    formData.append('file', file)
    formData.append('domain', domain)

    axios.post(`${API_BASE}/audit`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
      .then((res) => {
        setApiResult(res.data)
        setApiDone(true)
      })
      .catch((err) => {
        const errData = err.response?.data || {
          error: 'network_error',
          message: 'Could not connect to the analysis server. Make sure the backend is running.',
        }
        setApiError(errData)
        setApiDone(true)
      })
  }, [file, domain])

  // ── Animate through steps ─────────────────────────────────────────
  useEffect(() => {
    if (currentStep >= STEPS.length - 1) return

    // Don't advance past second-to-last step until API is done
    const isLastAnimStep = currentStep === STEPS.length - 2
    if (isLastAnimStep && !apiDone) return

    const timer = setTimeout(() => {
      setCurrentStep((s) => s + 1)
    }, STEPS[currentStep].duration)

    return () => clearTimeout(timer)
  }, [currentStep, apiDone])

  // ── When animation reaches final step, resolve ─────────────────────
  useEffect(() => {
    if (currentStep === STEPS.length - 1) {
      setTimeout(() => {
        if (apiError) {
          onError(apiError)
        } else if (apiResult) {
          onComplete(apiResult)
        }
      }, 600)
    }
  }, [currentStep, apiDone, apiResult, apiError, onComplete, onError])

  const progress = Math.round((currentStep / (STEPS.length - 1)) * 100)

  return (
    <div className="processing-page">
      <div className="processing-bg-glow" />

      <div className="processing-card animate-fade-in">
        {/* ── Logo ── */}
        <div className="processing-logo">
          <span>⚖️</span>
          <span>UnbiasedAI</span>
        </div>

        {/* ── Spinner ── */}
        <div className="processing-spinner-wrap">
          <div className="processing-spinner" />
          <div className="processing-spinner-inner" />
        </div>

        <h2 className="processing-title">Analysing your dataset</h2>
        <p className="processing-subtitle">
          Powered by Google Gemini AI · This takes about 5-10 seconds
        </p>

        {/* ── Progress Bar ── */}
        <div className="progress-bar processing-progress">
          <div
            className="progress-fill"
            style={{
              width: `${progress}%`,
              background: 'linear-gradient(90deg, var(--primary), var(--accent))',
            }}
          />
        </div>
        <div className="processing-pct">{progress}%</div>

        {/* ── Steps ── */}
        <div className="processing-steps">
          {STEPS.map((step, i) => {
            const done = i < currentStep
            const active = i === currentStep
            const pending = i > currentStep
            return (
              <div
                key={step.id}
                className={`p-step ${done ? 'p-step--done' : ''} ${active ? 'p-step--active' : ''} ${pending ? 'p-step--pending' : ''}`}
              >
                <div className="p-step__icon">
                  {done ? '✓' : active ? <span className="p-step__spin">◌</span> : step.icon}
                </div>
                <span className="p-step__label">{step.label}</span>
              </div>
            )
          })}
        </div>

        {/* ── File info ── */}
        <div className="processing-file-info">
          <span>📄 {file?.name}</span>
          <span>·</span>
          <span>{domain === 'hiring' ? '👔 Hiring dataset' : '🏦 Lending dataset'}</span>
        </div>
      </div>
    </div>
  )
}
