# 📊 StockPicker AI - Intelligent Investment Research Assistant

> **Automated stock analysis powered by AI agents** | **Real-time research** | **Multi-channel notifications**

StockPicker AI is an advanced multi-agent system that automates investment research by analyzing trending companies, performing deep financial analysis, and delivering personalized investment recommendations via email and mobile notifications.

---

## 🌟 Features

### 🔍 **Intelligent Company Discovery**

- Automatically identifies trending companies in your chosen sector
- Analyzes latest market news, earnings reports, and sector developments
- Ensures unique selections each time to avoid repetition

### 📈 **Deep Financial Research**

- Comprehensive fundamental analysis of each company
- Evaluates financial ratios, competitive positioning, and growth potential
- Assesses management quality, market trends, and risk factors

### 🎯 **Smart Stock Selection**

- Data-driven company ranking using quantitative and qualitative criteria
- Clear rationale for the top pick with detailed exclusion reasons
- Unbiased analytical approach avoiding repetitive selections

### ✉️ **Professional Multi-Channel Reporting**

- **Email Reports**: Executive-level summaries with personalized greetings and professional signatures
- **Mobile Notifications**: Concise push alerts for rapid updates via PushOver
- Coordinated messaging ensuring consistency across channels

### 🤖 **Autonomous Agent Orchestration**

- 7 specialized AI agents working collaboratively
- Sequential task execution with context passing
- Automated content generation and delivery management

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     USER INPUT                          │
│  (Sector, Number of Companies, Name, Email)             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│          Trending Company Finder Agent                  │
│  • Searches latest news (SerperDevTool)                 │
│  • Identifies top N trending companies                  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│          Financial Researcher Agent                     │
│  • Deep fundamental analysis                            │
│  • Financial ratios & competitive landscape             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│          Stock Picker Agent                             │
│  • Selects best investment candidate                    │
│  • Provides exclusion rationale                         │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│       Multi-Channel Content Creator Agent               │
│  • Drafts personalized email (HTML)                     │
│  • Creates mobile notification text                     │
└────────────────────┬────────────────────────────────────┘
                     │
           ┌─────────┴─────────┐
           ▼                   ▼
┌──────────────────┐  ┌──────────────────┐
│  Mail Sender     │  │  Mobile Notif    │
│  Agent           │  │  Sender Agent    │
│  (SendGrid)      │  │  (PushOver)      │
└────────┬─────────┘  └────────┬─────────┘
         │                     │
         └──────────┬──────────┘
                    ▼
┌─────────────────────────────────────────────────────────┐
│       Final Result Aggregator Agent                     │
│  • Consolidates delivery statuses                       │
│  • Provides unified success/failure report              │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### Prerequisites

Before you begin, ensure you have the following:

- **Python 3.10+** installed
- API keys for the following services:

| Service                | Purpose                            | Get Your Key                                    |
| ---------------------- | ---------------------------------- | ----------------------------------------------- |
| **OpenAI API**   | Powers all AI agents (GPT-4o-mini) | [platform.openai.com](https://platform.openai.com) |
| **Serper API**   | Web search for company research    | [serper.dev](https://serper.dev)                   |
| **SendGrid API** | Email delivery service             | [sendgrid.com](https://sendgrid.com)               |
| **PushOver API** | Mobile push notifications          | [pushover.net](https://pushover.net)               |

---

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/siddharth1310/stock_picker.git
   cd stock_picker
   ```
2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```
4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   # OpenAI Configuration
   OPENAI_API_KEY=your_openai_api_key_here

   # Serper Configuration (Web Search)
   SERPER_API_KEY=your_serper_api_key_here

   # SendGrid Configuration (Email)
   SENDGRID_API_KEY=your_sendgrid_api_key_here
   SENDGRID_MAIL_SENDER=verified-sender@yourdomain.com

   # PushOver Configuration (Mobile Notifications)
   PUSHOVER_USER=your_pushover_user_key_here
   PUSHOVER_TOKEN=your_pushover_api_token_here
   ```

   **Important Notes:**

   - `SENDGRID_MAIL_SENDER` must be a verified sender in your SendGrid account
   - Update tool - `send_email_tool.py` with your company/sender details for email signatures
5. **Configure email signature**

   Edit tool - `send_email_tool.py` to customize your sender details:

   ```python
   EMAIL_SIGNATURE = {
       "sender_name": "Your Name or Team",
       "sender_title": "Your Title",
       "company_name": "Your Company",
       "contact_email": "your-email@company.com",
       "contact_phone": "+1 (555) 123-4567",
       "website": "www.yourcompany.com"
   }
   ```

---

## ▶️ Running the Project

From the project root, run:

```bash
crewai run
```

You'll be prompted to enter:

1. **Your Name** - Used for personalized email greetings
2. **Investment Sector** - e.g., Technology, Healthcare, Energy
3. **Number of Companies** - How many companies to analyze
4. **Email Address** - Where to send the research report

### Example Interaction

```
============================================================
📊 STOCK PICKER - Investment Research Assistant
============================================================

👤 Enter your name: Siddharth
📌 Enter the sector you want to invest in (e.g., Technology, Healthcare): Technology
🔢 How many companies should we analyze? 5
📧 Enter your email address to receive the report: siddharth.singh@example.com

============================================================
✅ Thanks Siddharth! Starting analysis...
============================================================
```

The system will then:

1. ✅ Search for trending companies in the Technology sector
2. ✅ Research each company thoroughly
3. ✅ Select the best investment candidate
4. ✅ Generate personalized email and mobile notification
5. ✅ Deliver both reports automatically

---

## 📁 Project Structure

```
stock_picker/
│
├── src/
│   └── stock_picker/
│       ├── config/
│       │   ├── agents.yaml          # Agent definitions
│       │   └── tasks.yaml           # Task configurations
│       ├── tools/
│       │   ├── send_email_tool.py   # SendGrid integration (includes email signature config)
│       │   └── push_notification_tool.py  # PushOver integration
│       ├── schemas.py               # Pydantic models
│       ├── crew.py                  # CrewAI orchestration
│       └── main.py                  # Entry point
│
├── requirements.txt                 # Python dependencies
├── .env                            # Environment variables (not in git)
├── .gitignore
└── README.md
├── knowledge/
├── tests/
└── uv.lock
```

---

## 🛠️ Technical Stack

| Component                        | Technology         |
| -------------------------------- | ------------------ |
| **AI Framework**           | CrewAI             |
| **LLM**                    | OpenAI GPT-4o-mini |
| **Web Search**             | Serper API         |
| **Email Service**          | SendGrid API       |
| **Push Notifications**     | PushOver API       |
| **Data Validation**        | Pydantic           |
| **Environment Management** | python-dotenv      |

---

## 📦 Dependencies

Key Python packages:

```
crewai>=0.70.0
crewai-tools>=0.12.0
openai>=1.0.0
pydantic>=2.0.0
sendgrid>=6.11.0
python-dotenv>=1.0.0
requests>=2.31.0
```

Install all dependencies with:

```bash
pip install -r requirements.txt
```

---

## 🔒 Security Best Practices

- ✅ Never commit `.env` file to version control
- ✅ Use environment variables for all sensitive credentials
- ✅ Verify sender email addresses in SendGrid before use
- ✅ Rotate API keys regularly
- ✅ Use `.gitignore` to exclude sensitive files

---

## 📊 Output Files

The system generates structured JSON outputs in the `output/` directory:

```
output/
├── trending_companies.json         # Initial company discoveries
├── research_report.json            # Detailed financial analysis
├── decision.json                   # Final stock pick with rationale
├── content_composition.json        # Email & notification drafts
├── send_email.json                 # Email delivery status
├── send_mobile_notification.json   # Push notification status
└── final_aggregated_result.json    # Combined delivery report
```

---

## 🎯 Key Features Explained

### 1. **Structured Output with Pydantic**

All agent outputs follow strict Pydantic schemas ensuring:

- Type safety and validation
- Consistent data structures
- Easy downstream consumption

### 2. **Context-Aware Task Execution**

Tasks pass context sequentially:

```
Trending Companies → Research → Stock Pick → Content → Delivery
```

### 3. **Multi-Channel Coordination**

Email and mobile notifications are:

- Generated simultaneously
- Synchronized in messaging
- Delivered independently
- Aggregated for unified reporting

### 4. **Professional Email Formatting**

- Personalized greetings using recipient name
- HTML-formatted content
- Automatic signature appending
- Responsive design

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: `SendGrid API key not found`

- **Solution**: Ensure `SENDGRID_API_KEY` is set in `.env` and the sender email is verified

**Issue**: `No search results from Serper`

- **Solution**: Check `SERPER_API_KEY` is valid and you haven't exceeded rate limits

**Issue**: `Email has duplicate signatures`

- **Solution**: Ensure agent prompts instruct NOT to add signatures (they're appended automatically)

**Issue**: `PushOver notification not received`

- **Solution**: Verify `PUSHOVER_USER` and `PUSHOVER_TOKEN` are correct and your device is registered

---

## 📞 Support

For questions, issues, or feature requests:

- 🐛 Open an issue on [GitHub Issues](https://github.com/ysiddharth1310/stockpicker-ai/issues)
- 📧 Email: <siddharthwolverine@gmail.com>
- 💼 LinkedIn: [LinkedIn](https://www.linkedin.com/in/siddharth-singh-021b34193/)

---

## 🙏 Acknowledgments

- **CrewAI** - For the powerful multi-agent framework
- **OpenAI** - For GPT-4o-mini language model
- **Serper** - For real-time web search capabilities
- **SendGrid & PushOver** - For reliable communication channels
- **ChatGpt & Perplexity** - Grateful for helping refine the syntax and elevate the quality of this project.

---

## 🌟 Star History

If you find this project helpful, please consider giving it a ⭐ on GitHub!

---

## 👤 Author

Created by **Siddharth Singh**. Find me on [LinkedIn](https://www.linkedin.com/in/siddharth-singh-021b34193/)

*Automating investment research, one agent at a time.*
