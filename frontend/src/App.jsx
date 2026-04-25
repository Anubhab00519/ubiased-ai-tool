import { useState } from 'react'
import LandingPage from './pages/LandingPage'
import UploadPage from './pages/UploadPage'
import ProcessingPage from './pages/ProcessingPage'
import ReportPage from './pages/ReportPage'

// App-level state machine — 4 screens
// screen: 'landing' | 'upload' | 'processing' | 'report'

export default function App() {
  const [screen, setScreen] = useState('landing')
  const [uploadedFile, setUploadedFile] = useState(null)
  const [domain, setDomain] = useState('hiring')
  const [reportData, setReportData] = useState(null)
  const [errorData, setErrorData] = useState(null)

  const goTo = (s) => setScreen(s)

  const handleUploadStart = (file, selectedDomain) => {
    setUploadedFile(file)
    setDomain(selectedDomain)
    setReportData(null)
    setErrorData(null)
    setScreen('processing')
  }

  const handleReportReady = (data) => {
    setReportData(data)
    setScreen('report')
  }

  const handleError = (err) => {
    setErrorData(err)
    setScreen('upload')
  }

  const handleReset = () => {
    setUploadedFile(null)
    setReportData(null)
    setErrorData(null)
    setDomain('hiring')
    setScreen('upload')
  }

  return (
    <>
      {screen === 'landing' && (
        <LandingPage onStart={() => goTo('upload')} />
      )}
      {screen === 'upload' && (
        <UploadPage
          onUpload={handleUploadStart}
          errorData={errorData}
          onBack={() => goTo('landing')}
        />
      )}
      {screen === 'processing' && (
        <ProcessingPage
          file={uploadedFile}
          domain={domain}
          onComplete={handleReportReady}
          onError={handleError}
        />
      )}
      {screen === 'report' && (
        <ReportPage
          data={reportData}
          onReset={handleReset}
        />
      )}
    </>
  )
}
