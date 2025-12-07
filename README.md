# VENOM - AI-Powered Solana Trading Bot

<div align="center">

**Autonomous neural trading system for Solana blockchain**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Solana](https://img.shields.io/badge/Blockchain-Solana-purple.svg)](https://solana.com/)

</div>

---

## Overview

VENOM is a sophisticated AI trading bot designed for automated cryptocurrency trading on the Solana blockchain, specifically targeting Pump.fun tokens. It leverages machine learning algorithms, real-time market analysis, and advanced risk management to execute trades autonomously 24/7.

### Key Features

- **AI-Driven Trading**: Advanced machine learning models (XGBoost, LightGBM) for token prediction and analysis
- **Real-Time Execution**: Ultra-fast trade execution (6ms response time) with WebSocket integration
- **Smart Wallet Management**: Auto-generated, encrypted, non-custodial Solana wallets with AES-256 security
- **Risk Management**: Automated stop-loss, take-profit, honeypot detection, and rug-pull protection
- **Live Dashboard**: Real-time PnL tracking, position monitoring, and performance analytics
- **Simulation Mode**: Risk-free testing environment with virtual SOL for strategy validation
- **Pattern Recognition**: Analyzes 50+ signals per token including whale movements, migration patterns, and market sentiment

---

## Architecture

```
VENOM/
├── Core Application
│   ├── app.py                          # Flask web application & API
│   ├── database_bot.py                 # Database management (SQLite)
│   └── config.py                       # Configuration & API settings
│
├── Trading Engine
│   ├── ai_trading_engine.py            # Neural prediction system
│   ├── trading_service_optimized.py    # Trade execution engine
│   ├── optimized_bot_worker.py         # Bot worker processes
│   ├── solana_trader_instance.py       # Solana blockchain interface
│   └── solana_trader.py                # Trading operations
│
├── AI & Machine Learning
│   ├── train_advanced_models.py        # Model training pipeline
│   ├── feature_extractor.py            # Feature engineering
│   ├── pattern_discovery_bot.py        # Pattern recognition
│   ├── continuous_learning_system.py   # Auto-retraining system
│   └── models/                         # Trained ML models
│
├── Market Analysis
│   ├── onchain_analyzer.py             # On-chain data analysis
│   ├── wallet_analyzer.py              # Wallet behavior tracking
│   ├── liquidity_analyzer.py           # Liquidity monitoring
│   ├── sentiment_analyzer.py           # Market sentiment analysis
│   ├── pump_dump_detector.py           # Pump & dump detection
│   └── sniper_detector.py              # Sniper bot detection
│
├── Security & Verification
│   ├── wallet_generator.py             # Secure wallet creation
│   ├── token_verifier.py               # Token access verification
│   ├── payment_verifier.py             # On-chain payment verification
│   ├── authority_checker.py            # Token authority validation
│   └── bundle_detector.py              # Bundle attack detection
│
├── Web Interface
│   ├── templates/
│   │   ├── landing.html                # Landing page
│   │   ├── bot.html                    # Trading dashboard
│   │   ├── admin.html                  # Admin panel
│   │   └── docs.html                   # Documentation
│   └── static/                         # CSS, JS, images
│
└── Utilities
    ├── console_logger.py               # Real-time logging
    ├── system_limits.py                # Safety parameters
    └── dex_api.py                      # DEX API integration
```

---

## Technology Stack

### Backend
- **Python 3.9+**: Core programming language
- **Flask 3.0.0**: Web framework & REST API
- **SQLite**: Database for trades, wallets, and analytics

### Blockchain Integration
- **Solana SDK (solana-py 0.30.2)**: Blockchain interactions
- **Solders 0.18.1**: Solana transaction handling
- **WebSockets 11.0.3**: Real-time blockchain event streaming

### Machine Learning
- **scikit-learn 1.5.2**: ML framework
- **XGBoost 2.1.3**: Gradient boosting models
- **LightGBM 4.5.0**: Fast tree-based algorithms
- **imbalanced-learn 0.12.4**: Handling imbalanced datasets
- **Pandas 2.2.3 & NumPy 2.1.3**: Data processing

### Additional Libraries
- **aiohttp 3.9.1**: Async HTTP requests
- **httpx 0.23.3**: Advanced HTTP client
- **Rich 13.7.1**: Terminal UI formatting
- **Cryptography 42.0.5**: Wallet encryption

---

## Installation

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Solana wallet (for live trading)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/Venom.git
cd Venom
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables**
Create a `.env` file in the root directory:
```env
# API Keys
HELIUS_API_KEY=your_helius_api_key_here
SOLSCAN_API_KEY=your_solscan_api_key_here
INSIGHTX_API_KEY=your_insightx_api_key_here

# Security
SECRET_KEY=your_secret_key_for_session_encryption

# Optional: Database
DATABASE_URL=sqlite:///trading_bot.db
```

4. **Initialize the database**
```bash
python -c "from database_bot import db; db.init_db()"
```

5. **Launch VENOM**
```bash
python app.py
```

Access the dashboard at: **http://localhost:5002**

---

## Configuration

### Token Access
Edit `payment_config.py` to configure token-gated access:
```python
PAYMENT_WALLET_ADDRESS = 'YOUR_SOLANA_WALLET_ADDRESS'
TOKEN_REQUIREMENT = 10000000  # Number of tokens required for live trading
```

### Trading Parameters
Adjust `config.py` for risk thresholds and trading limits:
```python
RISK_THRESHOLDS = {
    "WHALE_PERCENTAGE": 15,
    "MIN_LIQUIDITY_USD": 3000,
    "DEV_PERCENTAGE": 8,
    # ... other parameters
}
```

### System Limits
Configure `system_limits.py` for performance tuning:
```python
MAX_CONCURRENT_BOTS = 50  # Maximum simultaneous bot instances
MAX_POSITIONS_PER_USER = 10
RATE_LIMIT_REQUESTS = 100
```

---

## Usage

### Web Interface

1. **Register an account** at `/` (landing page)
2. **Activate simulation mode** to test strategies with virtual SOL
3. **Configure trading parameters** in the bot dashboard
4. **Start the bot** and monitor performance in real-time
5. **Switch to live trading** after verifying token holdings

### API Endpoints

#### Authentication
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

#### Bot Control
- `GET /api/bot/status` - Get bot status
- `POST /api/bot/start` - Start trading bot
- `POST /api/bot/stop` - Stop trading bot
- `GET /api/bot/stats` - Performance statistics

#### Wallet Operations
- `GET /api/wallet/balance` - Get wallet balance
- `POST /api/wallet/generate` - Generate new wallet
- `GET /api/wallet/history` - Transaction history

#### Trading
- `GET /api/bot/trades` - Get trade history
- `GET /api/bot/positions` - Active positions
- `GET /api/bot/pnl` - Profit/Loss summary

---

## Features Breakdown

### AI Trading Engine
- **Multi-Model Ensemble**: Combines XGBoost, LightGBM, and Random Forest predictions
- **Real-Time Feature Extraction**: 50+ indicators per token
- **Adaptive Learning**: Continuous model retraining based on performance
- **Pattern Recognition**: Detects whale accumulation, migration patterns, and coordinated dumps

### Risk Management
- **Automated Stop-Loss**: Dynamic position sizing based on risk tolerance
- **Take-Profit Targets**: Multi-level profit-taking strategies
- **Honeypot Detection**: Validates token liquidity and contract safety
- **Rug-Pull Protection**: Analyzes holder distribution and dev wallet behavior
- **Bundle Detection**: Identifies and avoids coordinated bot attacks

### Market Analysis
- **On-Chain Analytics**: Real-time blockchain data analysis
- **Whale Tracking**: Monitors large wallet movements
- **Liquidity Analysis**: DEX liquidity pool monitoring
- **Sentiment Analysis**: Social media and market sentiment scoring
- **Sniper Detection**: Identifies instant buy patterns and insider trading

### Simulation Mode
- **Risk-Free Testing**: 10 virtual SOL starting balance
- **Full AI Capabilities**: Complete feature set without real funds
- **Unlimited Duration**: No time restrictions
- **Performance Analytics**: Same tracking as live mode

---

## Security

### Wallet Security
- **Non-Custodial**: Users maintain full control of private keys
- **AES-256 Encryption**: Military-grade wallet encryption
- **Secure Key Storage**: Encrypted database storage
- **One-Time Display**: Private keys shown only once during generation

### Application Security
- **Session Management**: Secure, encrypted sessions
- **Token Verification**: On-chain balance verification
- **Rate Limiting**: Protection against abuse
- **Input Validation**: Sanitized user inputs
- **SQL Injection Protection**: Parameterized queries

### Trading Security
- **Authority Validation**: Checks token mint authority
- **Liquidity Verification**: Validates pool depth
- **Holder Analysis**: Detects suspicious wallet patterns
- **Fresh Wallet Detection**: Identifies sybil attacks

---

## Performance

### Speed
- **6ms Trade Execution**: Ultra-low latency order placement
- **Real-Time Analysis**: 50+ signals processed in milliseconds
- **WebSocket Streaming**: Live market data with minimal delay

### Scalability
- **Multi-User Support**: Up to 50 concurrent bot instances
- **Async Processing**: Non-blocking I/O operations
- **Database Optimization**: Indexed queries and connection pooling

### Accuracy
- **ML Model Metrics**: Precision, recall, and F1-score tracking
- **Backtesting**: Historical performance validation
- **Continuous Learning**: Auto-retraining with new market data

---

## Analysis Tools

VENOM includes extensive analysis utilities:

- `analyze_wallet_strategy.py` - Wallet performance analysis
- `analyze_migrations.py` - Token migration tracking
- `analyze_patterns.py` - Market pattern discovery
- `check_pumpfun_pnl.py` - Pump.fun PnL calculator
- `deep_trade_analysis.py` - Detailed trade breakdowns
- And 100+ additional analysis scripts...

---

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## Roadmap

- [ ] Multi-chain support (Ethereum, BSC, Polygon)
- [ ] Advanced charting and technical indicators
- [ ] Mobile app (iOS/Android)
- [ ] Telegram bot integration
- [ ] Copy trading functionality
- [ ] Portfolio management tools
- [ ] Enhanced backtesting engine

---

## Disclaimer

**IMPORTANT**: Cryptocurrency trading involves significant risk. VENOM is provided "as-is" without warranties. Users are responsible for:

- Understanding market risks
- Complying with local regulations
- Securing their private keys
- Validating all trades before execution
- Managing their own funds

**This software is for educational and research purposes. Use at your own risk.**

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Support

For questions, issues, or feature requests:

- Open an issue on GitHub
- Check the documentation at `/docs`
- Review the codebase comments and docstrings

---

## Acknowledgments

- Solana Foundation for blockchain infrastructure
- scikit-learn and XGBoost teams for ML frameworks
- Flask community for web framework
- All contributors and testers

---

<div align="center">

**⚡ Built for speed. Optimized for profit. Powered by AI. ⚡**

</div>
