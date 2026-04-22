
# QuantTrade – Intelligent Binance Futures Trading Bot (Testnet)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red.svg)
![Binance](https://img.shields.io/badge/Binance-Futures-yellow.svg)
![Status](https://img.shields.io/badge/status-production--ready-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A **highly modular, production-grade trading system** built for Binance Futures (USDT-M), featuring both a **powerful CLI engine** and an **interactive Streamlit dashboard**.

Designed with **scalability, fault tolerance, and clean architecture**, this project serves as a strong foundation for algorithmic trading systems, quantitative research, and real-time execution engines.

---

## ✨ Key Highlights

- ⚡ **Dual Interface System**
  - CLI for automation & scripting
  - Streamlit UI for intuitive manual trading

- 🎯 **Advanced Order Support**
  - MARKET (instant execution)
  - LIMIT (price-controlled execution)
  - STOP-LIMIT (risk-managed conditional trading)

- 🧠 **Robust System Design**
  - Layered architecture (Client → Logic → Validation → Interface)
  - Strict input validation before API calls
  - Fail-safe exception handling

- 📊 **Professional Logging System**
  - Timestamped logs for every action
  - Debug-friendly error tracking
  - Trade traceability for analysis

- 🔐 **Secure Configuration**
  - API keys managed via environment variables
  - Testnet-first design (zero financial risk)

---

## 📸 Execution Preview

### CLI Trade Output
```
==================================================
ORDER EXECUTION RESULT
==================================================
Order ID:     182736451
Symbol:       BTCUSDT
Side:         BUY
Type:         MARKET
Status:       FILLED
Quantity:     0.001
Executed Qty: 0.001
Avg Price:    87432.50
==================================================
Order placed successfully!
```

---

## 🛠️ Tech Stack

- **Core Language:** Python 3.8+
- **API Integration:** python-binance
- **Frontend UI:** Streamlit
- **Configuration:** python-dotenv
- **Logging:** Python logging module

---

## 📦 Installation

1. Clone repository
```
git clone https://github.com/Mandy2211/QuantExecEngine.git
cd QuantExecEngine
```

2. Setup environment
```
python -m venv venv
source venv/bin/activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Configure API keys
```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

---

## 🚀 Usage

### CLI Execution
```
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

```
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 50000
```

```
python cli.py --symbol BTCUSDT --side SELL --order-type STOP_LIMIT --quantity 0.001 --price 48000 --stop-price 48500
```

---

### 🌐 Streamlit Dashboard
```
streamlit run app.py
```

Access at: http://localhost:8501

---

## 📁 Project Architecture

```
quanttrade-binance-futures/
├── bot/
│   ├── client.py          # Binance API client abstraction
│   ├── orders.py          # Order execution engine
│   ├── validators.py      # Input validation layer
│   └── logging_config.py  # Centralized logging
├── cli.py                 # CLI interface
├── app.py                 # Streamlit UI
├── requirements.txt
└── logs/
```

---

## 🧪 Testing Strategy

- Fully tested on Binance Futures Testnet
- Validates:
  - Market order execution
  - Limit order placement
  - Stop-limit trigger conditions
- Logs verify correctness and traceability

---

## 🔧 Extensibility

- Add advanced order types (OCO, trailing stop)
- Integrate ML-based trading signals
- Connect to databases for trade analytics
- Deploy as a microservice or cloud-based bot

---

## 🧠 Engineering Insights

- Testnet-first approach ensures safe experimentation  
- Modular design enables easy scaling and feature addition  
- Logging-first mindset improves debugging and observability  
- Clean separation of concerns enhances maintainability  



## 🚀 Why This Project Stands Out

- Combines **backend engineering + fintech domain knowledge**
- Demonstrates **real-world API integration**
- Showcases **full-stack capability (CLI + UI)**
- Built with **production-level coding practices**

---

⭐ Built to bridge the gap between **academic learning and real-world trading systems**

