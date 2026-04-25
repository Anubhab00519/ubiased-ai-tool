import { useRef } from 'react'
import './ReportPage.css'
import jsPDF from 'jspdf'
import html2canvas from 'html2canvas'

const SEVERITY_CONFIG = {
  'Critical':    { color: 'var(--critical)', bg: 'var(--critical-bg)', badge: 'badge-critical', icon: '🚨' },
  'High Risk':   { color: 'var(--high)',     bg: 'var(--high-bg)',     badge: 'badge-high',     icon: '⚠️' },
  'Medium Risk': { color: 'var(--medium)',   bg: 'var(--medium-bg)',   badge: 'badge-medium',   icon: '⚡' },
  'Low Risk':    { color: 'var(--low)',      bg: 'var(--low-bg)',      badge: 'badge-low',       icon: '✅' },
}

function getSeverityConfig(level) {
  return SEVERITY_CONFIG[level] || SEVERITY_CONFIG['Low Risk']
}

function RiskBanner({ severity, maxDisparity, bestGroup }) {
  const cfg = getSeverityConfig(severity.level)
  return (
    <div className="risk-banner" style={{ '--banner-color': cfg.color, '--banner-bg': cfg.bg }}>
      <div className="risk-banner__icon">{cfg.icon}</div>
      <div className="risk-banner__content">
        <div className="risk-banner__level">{severity.level}</div>
        <div className="risk-banner__desc">{severity.label}</div>
        <div className="risk-banner__detail">
          {maxDisparity}% gap detected · Best performing group: <strong>{bestGroup}</strong>
        </div>
      </div>
      <div className="risk-banner__badge">
        <span className={`badge ${cfg.badge}`}>{severity.level.toUpperCase()}</span>
      </div>
    </div>
  )
}

function ColumnsDetected({ columnMap, outcomeCol }) {
  const entries = Object.entries(columnMap)
  return (
    <div className="report-section">
      <div className="report-section__header">
        <h2 className="report-section__title">
          <span>🔍</span> Columns Detected
        </h2>
        <p className="report-section__sub">
          The tool automatically identified what each column represents in the Indian social context.
        </p>
      </div>
      <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>Column Name</th>
              <th>Identified As</th>
              <th>Indian Proxy For</th>
              <th>Role</th>
            </tr>
          </thead>
          <tbody>
            {entries.map(([col, info]) => (
              <tr key={col}>
                <td>
                  <code className="col-code">{col}</code>
                </td>
                <td>
                  <span className="col-category">{info.category}</span>
                </td>
                <td style={{ color: 'var(--text-primary)', fontSize: '0.875rem' }}>
                  {info.proxy_description}
                </td>
                <td>
                  {col === outcomeCol ? (
                    <span className="badge badge-medium">Outcome Variable</span>
                  ) : info.category === 'performance' ? (
                    <span className="badge badge-low">Control Variable</span>
                  ) : (
                    <span className="badge badge-high">Proxy Variable</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

function BiasBreakdown({ groupStats, bestGroup }) {
  return (
    <div className="report-section">
      <div className="report-section__header">
        <h2 className="report-section__title">
          <span>📊</span> Bias Breakdown by Social Group
        </h2>
        <p className="report-section__sub">
          Selection rates compared across all identified social groups. The disparity is measured
          against the best-performing group.
        </p>
      </div>
      <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>Social Group</th>
              <th>Total Count</th>
              <th>Selected</th>
              <th>Selection Rate</th>
              <th>Gap vs Top Group</th>
              <th>Severity</th>
            </tr>
          </thead>
          <tbody>
            {groupStats
              .sort((a, b) => b.selection_rate_pct - a.selection_rate_pct)
              .map((stat, i) => {
                const cfg = getSeverityConfig(stat.severity.level)
                const isTop = stat.group === bestGroup
                return (
                  <tr key={i} className={isTop ? 'row--top' : ''}>
                    <td>
                      <div className="group-name">
                        {isTop && <span className="top-badge">★ Top</span>}
                        {stat.group}
                      </div>
                    </td>
                    <td style={{ color: 'var(--text-primary)', fontWeight: 600 }}>
                      {stat.total_count}
                    </td>
                    <td style={{ color: 'var(--text-primary)' }}>
                      {stat.positive_outcome_count}
                    </td>
                    <td>
                      <div className="rate-cell">
                        <span className="rate-value" style={{ color: cfg.color }}>
                          {stat.selection_rate_pct}%
                        </span>
                        <div className="rate-bar">
                          <div
                            className="rate-fill"
                            style={{
                              width: `${stat.selection_rate_pct}%`,
                              background: cfg.color,
                            }}
                          />
                        </div>
                      </div>
                    </td>
                    <td>
                      {stat.disparity_pct === 0 ? (
                        <span style={{ color: 'var(--low)', fontSize: '0.875rem' }}>
                          — reference group
                        </span>
                      ) : (
                        <span style={{ color: cfg.color, fontWeight: 700 }}>
                          -{stat.disparity_pct}%
                        </span>
                      )}
                    </td>
                    <td>
                      <span className={`badge ${cfg.badge}`}>{stat.severity.level}</span>
                    </td>
                  </tr>
                )
              })}
          </tbody>
        </table>
      </div>

      {/* Plain-English Rows */}
      <div className="plain-english-rows">
        {groupStats
          .sort((a, b) => b.disparity_pct - a.disparity_pct)
          .filter((s) => s.disparity_pct > 0)
          .map((stat, i) => {
            const cfg = getSeverityConfig(stat.severity.level)
            return (
              <div key={i} className="pe-row" style={{ '--pe-color': cfg.color, '--pe-bg': cfg.bg }}>
                <span className="pe-dot" />
                <p>{stat.plain_english}</p>
              </div>
            )
          })}
      </div>
    </div>
  )
}

function GeminiReport({ report }) {
  const fixes = [
    { title: report.fix_1_title, detail: report.fix_1_detail },
    { title: report.fix_2_title, detail: report.fix_2_detail },
    { title: report.fix_3_title, detail: report.fix_3_detail },
  ]

  return (
    <>
      {/* ── Gemini Explanation ── */}
      <div className="report-section">
        <div className="report-section__header">
          <h2 className="report-section__title">
            <span>✨</span> Gemini AI Analysis
          </h2>
          <div className="gemini-badge">
            <span>Powered by Google Gemini</span>
          </div>
        </div>

        <div className="gemini-cards">
          <div className="gemini-card gemini-card--summary">
            <div className="gc-label">What was found</div>
            <p className="gc-text">{report.summary}</p>
          </div>
          <div className="gemini-card gemini-card--legal">
            <div className="gc-label">⚖️ Legal Risk</div>
            <p className="gc-text">{report.legal_risk}</p>
          </div>
          <div className="gemini-card gemini-card--verdict">
            <div className="gc-label">Overall Verdict</div>
            <p className="gc-text gc-text--verdict">{report.overall_verdict}</p>
          </div>
        </div>
      </div>

      {/* ── Fix Suggestions ── */}
      <div className="report-section">
        <div className="report-section__header">
          <h2 className="report-section__title">
            <span>🛠️</span> Recommended Actions
          </h2>
          <p className="report-section__sub">
            Three specific steps your team can take to reduce bias in this dataset.
          </p>
        </div>
        <div className="fix-cards">
          {fixes.map((fix, i) => (
            <div key={i} className="fix-card">
              <div className="fix-number">0{i + 1}</div>
              <div className="fix-content">
                <h3 className="fix-title">{fix.title}</h3>
                <p className="fix-detail">{fix.detail}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </>
  )
}

function InterestRateBiasSection({ interestRateBias }) {
  if (!interestRateBias) return null;
  const { group_rates, max_rate_disparity, severity } = interestRateBias;
  const cfg = getSeverityConfig(severity.level);
  return (
    <div className="report-section">
      <div className="report-section__header">
        <h2 className="report-section__title">
          <span>💸</span> Interest Rate Bias
        </h2>
        <p className="report-section__sub">
          Average interest rates offered to each social group. Higher rates for marginalized groups may indicate bias in lending decisions.
        </p>
      </div>
      <div className="table-wrap">
        <table className="data-table">
          <thead>
            <tr>
              <th>Social Group</th>
              <th>Avg. Interest Rate</th>
              <th>Applicants</th>
              <th>Min Rate</th>
              <th>Max Rate</th>
              <th>Gap vs Lowest</th>
            </tr>
          </thead>
          <tbody>
            {group_rates.map((row, i) => (
              <tr key={i}>
                <td>{row.group}</td>
                <td style={{ color: cfg.color, fontWeight: 600 }}>{row.avg_interest_rate}%</td>
                <td>{row.applicant_count}</td>
                <td>{row.min_rate != null ? row.min_rate + '%' : '-'}</td>
                <td>{row.max_rate != null ? row.max_rate + '%' : '-'}</td>
                <td style={{ color: row.rate_disparity > 0 ? cfg.color : 'var(--low)' }}>
                  {row.rate_disparity > 0 ? '+' + row.rate_disparity + '%' : '— reference'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="interest-severity-banner" style={{ background: cfg.bg, color: cfg.color, marginTop: 16, padding: 12, borderRadius: 8 }}>
        <strong>{severity.level}:</strong> Max disparity of {max_rate_disparity}% in interest rates across groups.
        <span style={{ marginLeft: 8 }}>{severity.label}</span>
      </div>
    </div>
  );
}

export default function ReportPage({ data, onReset }) {
  const reportRef = useRef()

  const { bias_results, column_map, outcome_column, gemini_report, domain,
          total_rows, total_rows_analyzed } = data

  const handleDownloadPDF = async () => {
    const btn = document.getElementById('pdf-download-btn')
    if (btn) btn.textContent = 'Generating PDF...'

    try {
      const canvas = await html2canvas(reportRef.current, {
        backgroundColor: '#0A0E1A',
        scale: 1.5,
        useCORS: true,
        logging: false,
      })

      const imgData = canvas.toDataURL('image/jpeg', 0.92)
      const pdf = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4' })

      const pageW = pdf.internal.pageSize.getWidth()
      const pageH = pdf.internal.pageSize.getHeight()
      const imgH = (canvas.height * pageW) / canvas.width
      let yPos = 0

      while (yPos < imgH) {
                          <p>Generated by <strong>UnbiasedAI</strong> · India-first Bias Detection Tool</p>
        pdf.addImage(imgData, 'JPEG', 0, -yPos, pageW, imgH)
        yPos += pageH
      }

      const timestamp = new Date().toISOString().slice(0, 10)
      pdf.save(`UnbiasedAI_Bias_Report_${timestamp}.pdf`)
    } catch (err) {
      console.error('PDF generation failed:', err)
      alert('PDF generation failed. Try again.')
    } finally {
      if (btn) btn.textContent = '↓ Download PDF Report'
    }
  }

  return (
    <div className="report-page">
      {/* ── Navbar ── */}
      <nav className="report-nav">
        <div className="container report-nav__inner">
          <div className="report-nav__logo">
            <span>⚖️</span>
            <span>UnbiasedAI</span>
          </div>
          <div className="report-nav__actions">
            <button id="report-new-btn" className="btn-secondary" onClick={onReset}>
              + New Audit
            </button>
            <button
              id="pdf-download-btn"
              className="btn-primary"
              onClick={handleDownloadPDF}
            >
              ↓ Download PDF Report
            </button>
          </div>
        </div>
      </nav>

      {/* ── Report Content ── */}
      <div className="container report-container" ref={reportRef}>

        {/* ── Report Header ── */}
        <div className="report-header animate-fade-in-up">
          <div className="report-meta">
            <span>📄 {domain === 'hiring' ? 'Hiring Dataset' : 'Lending Dataset'}</span>
            <span>·</span>
            <span>{total_rows} total rows</span>
            <span>·</span>
            <span>{total_rows_analyzed} rows analysed</span>
            <span>·</span>
            <span>{new Date().toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' })}</span>
          </div>
          <h1 className="report-title">Bias Audit Report</h1>
          <p className="report-powered">
            Powered by Google Gemini AI · UnbiasedAI Indian Bias Detection Tool
          </p>
        </div>

        {/* ── Section 1: Risk Banner ── */}
        <div className="animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
          <RiskBanner
            severity={bias_results.overall_severity}
            maxDisparity={bias_results.max_disparity_pct}
            bestGroup={bias_results.best_performing_group}
          />
        </div>

        {/* ── Section 2: Columns Detected ── */}
        <div className="animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
          <ColumnsDetected columnMap={column_map} outcomeCol={outcome_column} />
        </div>

        {/* ── Section 2.5: Interest Rate Bias ── */}
        <div className="animate-fade-in-up" style={{ animationDelay: '0.25s' }}>
          <InterestRateBiasSection interestRateBias={bias_results.interest_rate_bias} />
        </div>

        {/* ── Section 3: Bias Breakdown ── */}
        <div className="animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
          <BiasBreakdown
            groupStats={bias_results.group_stats}
            bestGroup={bias_results.best_performing_group}
          />
        </div>

        {/* ── Sections 4 & 5: Gemini Report + Fixes ── */}
        <div className="animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
          <GeminiReport report={gemini_report} />
        </div>

        {/* ── Footer ── */}
        <div className="report-footer">
          <p>Generated by <strong>UnbiasedAI</strong> · India-first Bias Detection Tool</p>
          <p>Powered by Google Gemini AI · Statistical Parity Difference (Industry Standard Fairness Metric)</p>
        </div>
      </div>

      {/* ── Bottom Download CTA ── */}
      <div className="report-bottom-cta">
        <div className="container" style={{ display: 'flex', gap: 16, justifyContent: 'center', alignItems: 'center' }}>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>
            Share this report with your legal or compliance team
          </p>
          <button className="btn-primary" onClick={handleDownloadPDF} id="bottom-pdf-btn">
            ↓ Download PDF Report
          </button>
          <button className="btn-secondary" onClick={onReset} id="bottom-new-btn">
            + Audit Another Dataset
          </button>
        </div>
      </div>
    </div>
  )
}
