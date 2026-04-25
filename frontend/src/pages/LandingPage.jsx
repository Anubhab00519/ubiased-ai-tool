import './LandingPage.css'

const STATS = [
  { value: '73%', label: 'of Indian companies have never audited their AI for bias' },
  { value: '43pts', label: 'average selection rate gap between upper & lower caste applicants' },
  { value: '₹50L+', label: 'potential fine under AI Ethics & Accountability Bill 2025' },
]

const FEATURES = [
  {
    icon: '🔍',
    title: 'Auto-Detects Indian Proxies',
    desc: 'Identifies caste signals in surnames, religious demographics in pincodes, and class markers in college names — automatically.',
  },
  {
    icon: '📊',
    title: 'Statistical Parity Analysis',
    desc: 'Calculates selection rate gaps across every social group found in your data using the industry-standard fairness metric.',
  },
  {
    icon: '🤖',
    title: 'Gemini AI Explanation',
    desc: 'Google Gemini translates complex bias scores into plain English that any HR manager or compliance officer can act on.',
  },
  {
    icon: '⚖️',
    title: 'Legal Risk Assessment',
    desc: 'Flags exposure under India\'s AI Ethics & Accountability Bill 2025 and the Digital Personal Data Protection Act.',
  },
  {
    icon: '🇮🇳',
    title: 'Built for India Only',
    desc: 'Every other bias tool was built for race and gender in the West. We are the first tool for India\'s actual social categories.',
  },
  {
    icon: '📄',
    title: 'PDF Compliance Report',
    desc: 'Download a professional audit report your legal and compliance team can actually use — in one click.',
  },
]

export default function LandingPage({ onStart }) {
  return (
    <div className="landing">
      {/* ── Navbar ── */}
      <nav className="landing-nav">
        <div className="container landing-nav__inner">
          <div className="landing-nav__logo">
            <span className="logo-icon">⚖️</span>
            <span className="logo-text">UnbiasedAI</span>
            <span className="logo-badge">BETA</span>
          </div>
          <div className="landing-nav__links">
            <span className="nav-tag">🇮🇳 Built for India</span>
          </div>
        </div>
      </nav>

      {/* ── Hero ── */}
      <section className="hero">
        <div className="hero__bg-grid" />
        <div className="hero__bg-glow hero__bg-glow--1" />
        <div className="hero__bg-glow hero__bg-glow--2" />
        <div className="container hero__content">


          <h1 className="hero__headline animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
            Is your AI discriminating against Indian communities?
          </h1>

          <p className="hero__subline animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
            Find out in 2 minutes. Upload your hiring or lending dataset and get an instant compliance report.
          </p>

          <div className="hero__actions animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
            <button className="btn-primary" onClick={onStart}>
              Start Free Audit <span className="cta-arrow">→</span>
            </button>
            <a href="/sample_dataset.csv" download className="btn-secondary">
              Download Sample
            </a>
          </div>

          <p className="hero__disclaimer animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
            No account needed · Your data never leaves the session · Fully free
          </p>
        </div>
      </section>

      {/* ── Stats Bar ── */}
      <section className="stats-bar">
        <div className="container stats-bar__inner">
          {STATS.map((s, i) => (
            <div key={i} className="stat-item animate-fade-in-up" style={{ animationDelay: `${0.2 * i}s` }}>
              <span className="stat-value">{s.value}</span>
              <span className="stat-label">{s.label}</span>
            </div>
          ))}
        </div>
      </section>

      {/* ── Problem Section ── */}
      <section className="problem-section">
        <div className="container problem-section__inner">
          <div className="problem-content">
            <p className="section-label">The Problem</p>
            <h2>Current tools don't understand India</h2>
            <p className="problem-desc">
              Meanwhile, India's AI Ethics & Accountability Bill 2025 now <strong>legally
              mandates</strong> bias audits for companies using AI in hiring and lending.
              There is currently no tool for Indian companies to comply. Until now.
            </p>
          </div>
          <div className="problem-visual">
            <div className="problem-card problem-card--bad">
              <div className="pc-header">
                <span className="pc-dot pc-dot--red" />
                <span>Western Bias Tools</span>
              </div>
              <div className="pc-row pc-row--strike">✗ Detects race</div>
              <div className="pc-row pc-row--strike">✗ Detects gender</div>
              <div className="pc-row pc-row--missing">? Caste — not supported</div>
              <div className="pc-row pc-row--missing">? Religion — not supported</div>
              <div className="pc-row pc-row--missing">? Regional identity — not supported</div>
            </div>
            <div className="problem-card problem-card--good">
              <div className="pc-header">
                <span className="pc-dot pc-dot--green" />
                <span>UnbiasedAI</span>
              </div>
              <div className="pc-row pc-row--check">✓ Detects caste via surnames</div>
              <div className="pc-row pc-row--check">✓ Detects religion via pincodes</div>
              <div className="pc-row pc-row--check">✓ Detects class via college tier</div>
              <div className="pc-row pc-row--check">✓ Detects regional identity</div>
              <div className="pc-row pc-row--check">✓ Legal compliance report</div>
            </div>
          </div>
        </div>
      </section>

      {/* ── How It Works ── */}
      <section className="how-section">
        <div className="container">
          <p className="section-label" style={{ textAlign: 'center' }}>How It Works</p>
          <h2 style={{ textAlign: 'center', marginBottom: '48px' }}>
            From CSV to compliance report in 5 steps
          </h2>
          <div className="steps">
            {[
              { n: '01', title: 'Upload CSV', desc: 'Upload your hiring or lending dataset. Any column names work — the tool adapts.' },
              { n: '02', title: 'Auto-Detect Proxies', desc: 'AI identifies which columns contain Indian social identity signals: names, pincodes, colleges.' },
              { n: '03', title: 'Calculate Bias Scores', desc: 'Statistical Parity Difference is calculated for every social group found in the data.' },
              { n: '04', title: 'Gemini Explains It', desc: 'Google Gemini AI writes a plain-English report with legal risk and specific fix suggestions.' },
              { n: '05', title: 'Download Report', desc: 'One PDF your legal team can take to your compliance officer or board.' },
            ].map((step, i) => (
              <div key={i} className="step-card">
                <div className="step-number">{step.n}</div>
                <h3 className="step-title">{step.title}</h3>
                <p className="step-desc">{step.desc}</p>
                {i < 4 && <div className="step-arrow">→</div>}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── Features ── */}
      <section className="features-section">
        <div className="container">
          <p className="section-label" style={{ textAlign: 'center' }}>Capabilities</p>
          <h2 style={{ textAlign: 'center', marginBottom: '48px' }}>
            Built on Google technology.<br />Built for Indian reality.
          </h2>
          <div className="features-grid">
            {FEATURES.map((f, i) => (
              <div key={i} className="feature-card" style={{ animationDelay: `${i * 0.08}s` }}>
                <div className="feature-icon">{f.icon}</div>
                <h3 className="feature-title">{f.title}</h3>
                <p className="feature-desc">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA ── */}
      <section className="cta-section">
        <div className="container cta-section__inner">
          <div className="cta-glow" />
          <p className="section-label" style={{ textAlign: 'center' }}>Ready to audit?</p>
          <h2 style={{ textAlign: 'center' }}>
            Is your AI discriminating<br />against Indian communities?
          </h2>
          <p style={{ textAlign: 'center', maxWidth: '520px', margin: '16px auto 36px' }}>
            Upload any CSV and find out in under 2 minutes.
            No account. No installation. Just answers.
          </p>
          <div style={{ textAlign: 'center' }}>
            <button
              id="cta-audit-btn"
              className="btn-primary"
              onClick={onStart}
              style={{ fontSize: '1.1rem', padding: '18px 48px' }}
            >
              Start Free Audit →
            </button>
          </div>
        </div>
      </section>

      {/* ── Footer ── */}
      <footer className="landing-footer">
        <div className="container landing-footer__inner">
          <p>
            <strong>UnbiasedAI</strong> · India-first Bias Detection Tool
          </p>
          <p className="footer-sub">
            Powered by Google Gemini AI · Google Cloud Run · Firebase Hosting
          </p>
        </div>
      </footer>
    </div>
  )
}
