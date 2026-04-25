import { useState, useRef, useCallback } from 'react'
import './UploadPage.css'

const DOMAINS = [
  { id: 'hiring', label: '👔 Hiring / Recruitment', desc: 'Candidate selection datasets' },
  { id: 'lending', label: '🏦 Lending / Credit', desc: 'Loan approval datasets' },
]

export default function UploadPage({ onUpload, errorData, onBack }) {
  const [file, setFile] = useState(null)
  const [domain, setDomain] = useState('hiring')
  const [dragging, setDragging] = useState(false)
  const inputRef = useRef()

  const handleFile = (f) => {
    if (!f) return
    if (!f.name.endsWith('.csv')) {
      alert('Please upload a CSV file.')
      return
    }
    setFile(f)
  }

  const onDrop = useCallback((e) => {
    e.preventDefault()
    setDragging(false)
    const f = e.dataTransfer.files[0]
    handleFile(f)
  }, [])

  const onDragOver = (e) => { e.preventDefault(); setDragging(true) }
  const onDragLeave = () => setDragging(false)

  // Helper to check dataset type by column names
  const checkDatasetType = async (file) => {
    return new Promise((resolve) => {
      const reader = new FileReader()
      reader.onload = (e) => {
        const text = e.target.result
        const firstLine = text.split(/\r?\n/)[0]
        const columns = firstLine.toLowerCase()
        // Score-based heuristic to differentiate datasets reliably
        const hiringCols = ['hired', 'interview', 'experience', 'salary', 'job', 'role', 'candidate', 'recruitment']
        const lendingCols = ['loan', 'credit', 'sanctioned', 'interest', 'emi', 'mortgage', 'repayment', 'default', 'balance', 'approved', 'account']
        
        let hiringScore = 0;
        let lendingScore = 0;
        
        hiringCols.forEach(kw => { if (columns.includes(kw)) hiringScore++ })
        lendingCols.forEach(kw => { if (columns.includes(kw)) lendingScore++ })
        
        // Only flag as incorrect if the OTHER domain's score is strictly higher
        const isHiring = lendingScore > hiringScore ? false : true;
        const isLending = hiringScore > lendingScore ? false : true;
        
        resolve({ isHiring, isLending })
      }
      reader.readAsText(file)
    })
  }

  const handleSubmit = async () => {
    if (!file) return
    // Check dataset type
    const { isHiring, isLending } = await checkDatasetType(file)
    if (domain === 'hiring' && !isHiring) {
      alert('This does not look like a hiring/recruitment dataset. Please select the correct type or upload the correct file.')
      return
    }
    if (domain === 'lending' && !isLending) {
      alert('This does not look like a lending/credit dataset. Please select the correct type or upload the correct file.')
      return
    }
    onUpload(file, domain)
  }

  return (
    <div className="upload-page">
      {/* ── Navbar ── */}
      <nav className="upload-nav">
        <div className="container upload-nav__inner">
          <button className="back-btn" onClick={onBack} id="upload-back-btn">
            ← Back
          </button>
          <div className="upload-nav__logo">
            <span>⚖️</span>
            <span>UnbiasedAI</span>
          </div>
          <div style={{ width: 80 }} />
        </div>
      </nav>

      <div className="container upload-container">
        {/* ── Header ── */}
        <div className="upload-header animate-fade-in-up">
          <p className="section-label">Step 1 of 2</p>
          <h1>Upload Your Dataset</h1>
          <p className="upload-subtitle">
            Upload any CSV file from your hiring or lending process.
            The tool automatically detects Indian proxy columns — no manual configuration needed.
          </p>
        </div>

        {/* ── Error Banner ── */}
        {errorData && (
          <div className="error-banner animate-fade-in">
            <div className="error-banner__icon">⚠️</div>
            <div>
              <strong>Could not analyse this file</strong>
              <p>{errorData.message}</p>
              {errorData.error === 'insufficient_proxies' && (
                <a href="/sample_dataset.csv" download className="error-link">
                  ↓ Download our sample dataset to see the expected format
                </a>
              )}
            </div>
          </div>
        )}

        <div className="upload-layout">
          {/* ── Drop Zone ── */}
          <div
            className={`drop-zone ${dragging ? 'drop-zone--active' : ''} ${file ? 'drop-zone--filled' : ''}`}
            onDrop={onDrop}
            onDragOver={onDragOver}
            onDragLeave={onDragLeave}
            onClick={() => inputRef.current.click()}
            id="upload-dropzone"
          >
            <input
              ref={inputRef}
              type="file"
              accept=".csv"
              style={{ display: 'none' }}
              onChange={(e) => handleFile(e.target.files[0])}
              id="upload-file-input"
            />

            {file ? (
              <div className="drop-zone__filled">
                <div className="file-icon">📄</div>
                <div className="file-name">{file.name}</div>
                <div className="file-size">{(file.size / 1024).toFixed(1)} KB</div>
                <button
                  className="file-change-btn"
                  onClick={(e) => { e.stopPropagation(); setFile(null) }}
                >
                  Change file
                </button>
              </div>
            ) : (
              <div className="drop-zone__empty">
                <div className="drop-icon">
                  <span>☁️</span>
                </div>
                <p className="drop-title">Drag & drop your CSV here</p>
                <p className="drop-sub">or click to browse files</p>
                <div className="drop-hint">
                  <span>Supported columns:</span> name, pincode, college, outcome, and more
                </div>
              </div>
            )}
          </div>


          {/* ── Right Panel ── */}
          <div className="upload-right">
            {/* Domain Selection */}
            <div className="domain-section">
              <h3 className="upload-section-title">Dataset Type</h3>
              <div className="domain-options">
                {DOMAINS.map((d) => (
                  <button
                    key={d.id}
                    id={`domain-${d.id}`}
                    className={`domain-option ${domain === d.id ? 'domain-option--active' : ''}`}
                    onClick={() => setDomain(d.id)}
                  >
                    <span className="domain-label">{d.label}</span>
                    <span className="domain-desc">{d.desc}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* What we detect */}
            <div className="detect-info">
              <h3 className="upload-section-title">What we detect</h3>
              <div className="detect-list">
                {[
                  { icon: '👤', label: 'Names', proxy: 'Caste via surnames' },
                  { icon: '📍', label: 'Pincodes / Areas', proxy: 'Religion via demographics' },
                  { icon: '🎓', label: 'College / Institution', proxy: 'Class via tier ranking' },
                  { icon: '💼', label: 'Occupation', proxy: 'Caste-linked professions' },
                  { icon: '🗺️', label: 'Region / State', proxy: 'Linguistic identity' },
                ].map((item, i) => (
                  <div key={i} className="detect-row">
                    <span className="detect-icon">{item.icon}</span>
                    <div>
                      <span className="detect-label">{item.label}</span>
                      <span className="detect-proxy">→ {item.proxy}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Sample download */}
            <div className="sample-box">
              <p className="sample-title">Not sure what format to use?</p>
              <a
                href="/sample_dataset.csv"
                download
                className="btn-secondary sample-download-btn"
                id="upload-sample-btn"
              >
                ↓ Download Sample Dataset
              </a>
            </div>
          </div>
        </div>

        {/* ── Submit ── */}
        <div className="upload-submit">
          <button
            id="upload-submit-btn"
            className="btn-primary upload-submit-btn"
            onClick={handleSubmit}
            disabled={!file}
          >
            {file ? `Analyse "${file.name}" →` : 'Select a CSV file first'}
          </button>
          <p className="upload-privacy">
            🔒 Your data is processed locally and never stored on our servers
          </p>
        </div>
      </div>
    </div>
  )
}
