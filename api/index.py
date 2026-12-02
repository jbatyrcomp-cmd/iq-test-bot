from http.server import BaseHTTPRequestHandler
from bot.questions_seed import SEED_QUESTIONS


class handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        html_page = f"""<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IQ Test Bot — Vercel</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #f8fafc;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0;
      padding: 24px;
    }}
    .card {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.16);
      border-radius: 16px;
      padding: 32px;
      max-width: 480px;
      text-align: center;
    }}
    h1 {{ margin: 0 0 12px; font-size: 1.8rem; }}
    p {{ color: #cbd5e1; line-height: 1.6; }}
    .badge {{
      display: inline-block;
      margin-top: 16px;
      background: #fbbf24;
      color: #0f172a;
      font-weight: 700;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>🧠 IQ Test Telegram Bot</h1>
    <p>Bot Vercel serverless muhitida muvaffaqiyatli ishlamoqda.</p>
    <p>O'zbek, Rus va Ingliz tillarida {len(SEED_QUESTIONS)} ta noyob savol va PDF sertifikat.</p>
    <div class="badge">Status: Online ✅</div>
    <p style="margin-top:20px;">
      <a href="/api/webhook?setup=1" style="color:#93c5fd;font-weight:600;text-decoration:none;">
        🔗 Webhook'ni ulash / tekshirish →
      </a>
    </p>
  </div>
</body>
</html>""".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html_page)
