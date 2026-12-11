import { useMemo, useState } from 'react'
import axios from 'axios'
import './App.css'

const transactionTypes = [

  {
    value: 0,
    label: "Cash In"
  },

  {
    value: 1,
    label: "Cash Out"
  },

  {
    value: 2,
    label: "Payment"
  },

  {
    value: 3,
    label: "Transfer"
  }
];

const typeFields = {
  0: [
    { name: 'step', label: 'Step', type: 'number' },
    { name: 'deposit_amount', label: 'Deposit amount', type: 'number' },
    { name: 'oldbalanceOrg', label: 'Sender balance before', type: 'number' },
    { name: 'newbalanceOrig', label: 'Sender balance after', type: 'number' },
    { name: 'oldbalanceDest', label: 'Receiver balance before', type: 'number' },
    { name: 'newbalanceDest', label: 'Receiver balance after', type: 'number' },
  ],
  1: [
    { name: 'step', label: 'Step', type: 'number' },
    { name: 'withdraw_amount', label: 'Withdraw amount', type: 'number' },
    { name: 'oldbalanceOrg', label: 'Sender balance before', type: 'number' },
    { name: 'newbalanceOrig', label: 'Sender balance after', type: 'number' },
  ],
  2: [
    { name: 'step', label: 'Step', type: 'number' },
    { name: 'bill_amount', label: 'Bill amount', type: 'number' },
    { name: 'oldbalanceOrg', label: 'Sender balance before', type: 'number' },
    { name: 'newbalanceOrig', label: 'Sender balance after', type: 'number' },
  ],
  3: [
    { name: 'step', label: 'Step', type: 'number' },
    { name: 'amount', label: 'Amount', type: 'number' },
    { name: 'oldbalanceOrg', label: 'Sender balance before', type: 'number' },
    { name: 'newbalanceOrig', label: 'Sender balance after', type: 'number' },
    { name: 'oldbalanceDest', label: 'Receiver balance before', type: 'number' },
    { name: 'newbalanceDest', label: 'Receiver balance after', type: 'number' },
  ],
}

const typeDetails = {
  0: {
    title: 'Deposit path',
    detail: 'Cash in is reviewed by checking the deposit amount and the sender and receiver balances.',
  },
  1: {
    title: 'Withdrawal path',
    detail: 'Cash out is reviewed by checking the withdraw amount, the balance drop, and late-step activity.',
  },
  2: {
    title: 'Payment path',
    detail: 'Payment is flagged when the sender balance drops more than the bill amount.',
  },
  3: {
    title: 'Transfer path',
    detail: 'Transfer is reviewed by checking both balances and whether the receiver was credited.',
  },
}

const initialForm = {
  step: 18,
  transaction_type: 1,
  amount: 12500,
  oldbalanceOrg: 18000,
  newbalanceOrig: 5500,
  oldbalanceDest: 4200,
  newbalanceDest: 16800,
  bank_name: '',
  account_holder: '',
  available_balance: 18000,
  deposit_amount: 12500,
  withdraw_amount: 12500,
  merchant_name: '',
  payment_method: '',
  bill_amount: 12500,
  sender_name: '',
  sender_account: '',
  receiver_name: '',
  receiver_account: '',
  transfer_reference: '',
}

const formatCurrency = (value) =>
  new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: 'INR',
    maximumFractionDigits: 2,
  }).format(Number(value || 0))

const getTimeline = (step) => {
  const percent = Math.min(100, Math.round((step / 95) * 100))

  if (step >= 90) {
    return {
      percent,
      title: 'Late-window activity',
      detail: 'This transaction is near the end of the observed timeline and deserves closer attention.',
    }
  }

  if (step <= 10) {
    return {
      percent,
      title: 'Early-window activity',
      detail: 'This transaction appears in the early section of the timeline and looks controlled so far.',
    }
  }

  return {
    percent,
    title: 'Normal flow',
    detail: 'This transaction is in the middle of the timeline and does not show an immediate timing anomaly.',
  }
}

const getTypeTitle = (type) => transactionTypes.find((item) => item.value === type)?.label || 'Transaction'

const getRiskScore = (prediction, senderDelta, receiverDelta, amount) => {
  if (prediction === 'Fraudulent Transaction') {
    return 92
  }

  const movement = Math.min(100, Math.round((Math.abs(senderDelta) + Math.abs(receiverDelta)) / Math.max(amount, 1) * 100))
  return Math.max(18, Math.min(80, 20 + movement / 2))
}

const getActiveAmount = (form, currentType) => {
  if (currentType === 0) {
    return Number(form.deposit_amount || 0)
  }

  if (currentType === 1) {
    return Number(form.withdraw_amount || form.amount || 0)
  }

  if (currentType === 3) {
    return Number(form.bill_amount || form.amount || 0)
  }

  return Number(form.amount || 0)
}

function BarChart({ senderDelta, receiverDelta, amount }) {
  const bars = [
    { label: 'Sender', value: senderDelta, color: '#2563eb' },
    { label: 'Receiver', value: receiverDelta, color: '#8b5cf6' },
    { label: 'Amount', value: amount, color: '#0f9f7d' },
  ]

  const max = Math.max(...bars.map((item) => Math.abs(item.value)), 1)
  const width = 360
  const height = 220
  const baseline = height - 40
  const barWidth = 68
  const gap = 28

  return (
    <div className="chart-card">
      <p className="eyebrow">Visual insights</p>
      <h3>Balance movement</h3>
      <svg viewBox={`0 0 ${width} ${height}`} className="chart-svg" role="img" aria-label="Bar chart of transaction movement">
        <line x1="24" x2={width - 20} y1={baseline} y2={baseline} stroke="rgba(15, 23, 42, 0.12)" strokeWidth="2" />
        {bars.map((bar, index) => {
          const barHeight = Math.max(16, (Math.abs(bar.value) / max) * 120)
          const x = 40 + index * (barWidth + gap)
          const y = baseline - barHeight

          return (
            <g key={bar.label}>
              <rect x={x} y={y} width={barWidth} height={barHeight} rx="18" fill={bar.color} opacity="0.88" />
              <text x={x + barWidth / 2} y={baseline + 20} textAnchor="middle" className="chart-label">
                {bar.label}
              </text>
              <text x={x + barWidth / 2} y={y - 8} textAnchor="middle" className="chart-value">
                {formatCurrency(bar.value)}
              </text>
            </g>
          )
        })}
      </svg>
    </div>
  )
}

function TrendChart({ timelinePercent, riskScore }) {
  const width = 360
  const height = 220
  const padding = 28
  const values = [Math.max(12, timelinePercent * 0.7), Math.max(20, timelinePercent), Math.max(28, riskScore), riskScore]
  const step = (width - padding * 2) / (values.length - 1)
  const max = 100
  const min = 0

  const points = values.map((value, index) => ({
    x: padding + index * step,
    y: height - padding - ((value - min) / (max - min)) * (height - padding * 2),
  }))

  const linePath = points.map((point, index) => `${index === 0 ? 'M' : 'L'} ${point.x} ${point.y}`).join(' ')
  const areaPath = `${linePath} L ${points[points.length - 1].x} ${height - padding} L ${points[0].x} ${height - padding} Z`

  return (
    <div className="chart-card">
      <p className="eyebrow">Time analysis</p>
      <h3>Risk trend</h3>
      <svg viewBox={`0 0 ${width} ${height}`} className="chart-svg" role="img" aria-label="Trend chart of risk and timeline">
        <path d={areaPath} fill="rgba(37, 99, 235, 0.12)" />
        <path d={linePath} fill="none" stroke="#2563eb" strokeWidth="3" strokeLinecap="round" />
        {points.map((point, index) => (
          <g key={`${point.x}-${index}`}>
            <circle cx={point.x} cy={point.y} r="5.5" fill="#ffffff" stroke="#2563eb" strokeWidth="2.5" />
            <text x={point.x} y={height - 8} textAnchor="middle" className="chart-label">
              {['T1', 'T2', 'T3', 'T4'][index]}
            </text>
          </g>
        ))}
      </svg>
    </div>
  )
}

function App() {
  const [view, setView] = useState('review')
  const [form, setForm] = useState(initialForm)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [lastChecked, setLastChecked] = useState('Ready for analysis')

  const currentType = Number(form.transaction_type)
  const typeTitle = currentType === 0 ? 'Cash In' : getTypeTitle(currentType)
  const timeline = useMemo(() => getTimeline(Number(form.step)), [form.step])
  const senderDelta = Number(form.oldbalanceOrg) - Number(form.newbalanceOrig)
  const receiverDelta = Number(form.newbalanceDest) - Number(form.oldbalanceDest)
  const activeAmount = getActiveAmount(form, currentType)
  const prediction = result?.prediction || 'Awaiting review'
  const isFraud = prediction === 'Fraudulent Transaction'
  const riskScore = getRiskScore(prediction, senderDelta, receiverDelta, activeAmount)
  const typePolicy = typeDetails[currentType]
  const fraudReason = result?.reason || 'Run review to receive a specific fraud signal.'

  const statusClass = useMemo(() => {
    if (!result) return 'neutral'
    return isFraud ? 'fraud' : 'safe'
  }, [isFraud, result])

  const movementText = `${senderDelta >= 0 ? 'Sender balance dropped as expected.' : 'Sender balance moved unexpectedly.'} ${receiverDelta > 0 ? 'Receiver balance increased.' : 'Receiver balance did not move as expected.'}`

  const handleChange = (event) => {
    const { name, value } = event.target

    setForm((current) => ({
      ...current,
      [name]: ['step', 'transaction_type', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest', 'available_balance', 'deposit_amount', 'withdraw_amount', 'bill_amount'].includes(name)
        ? Number(value)
        : value,
    }))
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    setLoading(true)
    setError('')

    try {
      const response = await axios.post('http://127.0.0.1:8000/predict', {
        ...form,
        amount: getActiveAmount(form, currentType),
      })

      setResult(response.data)
      setLastChecked(new Date().toLocaleString())
    } catch (submissionError) {
      setError('Unable to reach the backend. Confirm FastAPI is running on port 8000.')
      setResult(null)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-shell">
      <div className="ambient ambient-one" />
      <div className="ambient ambient-two" />

      <header className="hero-panel glass-panel">
        <div className="hero-center">
          <p className="eyebrow">FraudGuard AI</p>
          <h1>FraudGuard AI</h1>
          <p className="hero-subtitle">Transaction detection system</p>
          <div className="nav-row">
            <button
              type="button"
              className={`nav-button ${view === 'review' ? 'active' : ''}`}
              onClick={() => setView('review')}
            >
              Review
            </button>
            <button
              type="button"
              className={`nav-button ${view === 'visualisations' ? 'active' : ''}`}
              onClick={() => setView('visualisations')}
            >
              Visualisations
            </button>
          </div>
        </div>
      </header>

      {view === 'review' ? (
        <main className="dashboard-shell glass-panel">
          <div className="dashboard-topline">
            <div>
              <p className="eyebrow">Current scan</p>
              <h2>{currentType === 0 ? 'Cash In' : typeTitle}</h2>
            </div>
            <div className="topline-meta">
              <span className={`status-pill ${statusClass}`}>{prediction}</span>
              <div>
                <p className="muted-label">Last checked</p>
                <strong>{lastChecked}</strong>
              </div>
            </div>
          </div>

          <div className="dashboard-grid">
            <section className="form-column">
              <form className="transaction-form" onSubmit={handleSubmit}>
                <label>
                  <span>Transaction type</span>
                  <select name="transaction_type" value={form.transaction_type} onChange={handleChange}>
                    {transactionTypes.map((type) => (
                      <option key={type.value} value={type.value}>{type.label}</option>
                    ))}
                  </select>
                </label>

                {typeFields[currentType].map((field) => (
                  <label key={field.name}>
                    <span>{field.label}</span>
                    <input
                      type={field.type}
                      name={field.name}
                      value={form[field.name]}
                      onChange={handleChange}
                    />
                  </label>
                ))}

                <div className="form-actions">
                  <button type="submit" className="primary-button" disabled={loading}>
                    {loading ? 'Analyzing…' : 'Run review'}
                  </button>
                </div>
              </form>

              {error ? <p className="status-note error-note">{error}</p> : null}
            </section>

            <section className="insight-column">
              <article className="insight-card">
                <p className="eyebrow">Fraud signal</p>
                <h3>{prediction}</h3>
                <p>{fraudReason}</p>
              </article>

              <article className="insight-card">
                <p className="eyebrow">Movement check</p>
                <h3>{formatCurrency(senderDelta)} · {formatCurrency(receiverDelta)}</h3>
                <p>{movementText}</p>
              </article>

              <article className="insight-card">
                <p className="eyebrow">Timing signal</p>
                <h3>{timeline.title}</h3>
                <p>{timeline.detail}</p>
              </article>

              <article className="insight-card">
                <p className="eyebrow">Type check</p>
                <h3>{typePolicy.title}</h3>
                <p>{typePolicy.detail}</p>
              </article>
            </section>
          </div>
        </main>
      ) : (
        <section className="visualisation-page glass-panel">
          <div className="visualisation-header">
            <div>
              <p className="eyebrow">Visualisations</p>
              <h2>Charts and graphs</h2>
            </div>
            <button type="button" className="secondary-button" onClick={() => setView('review')}>
              Back to review
            </button>
          </div>

          <div className="visualisation-grid">
            <BarChart senderDelta={senderDelta} receiverDelta={receiverDelta} amount={activeAmount} />
            <TrendChart timelinePercent={timeline.percent} riskScore={riskScore} />
          </div>
        </section>
      )}
    </div>
  )
}

export default App
