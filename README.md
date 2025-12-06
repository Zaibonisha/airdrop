Airdrop Automation Dashboard

The Airdrop Automation Dashboard is a full-stack web application that allows users to manage their crypto wallets, track balances, visualize activity, and automate workflows through various integration platforms such as Make.com, Zapier, n8n, Monday.com, Discord, and Telegram.

This dashboard centralizes crypto management and connects it with automation tools for real-time notifications and workflow triggers.

🚀 Features
🔐 User Authentication

Register and login using email and password

Protected routes using JWT stored in localStorage

💼 Wallet Management

Add multiple crypto wallets

Reset wallets to default demo mode

View wallet balances and timestamps

Automatic fetching from backend or fallback demo data

📊 Activity Heatmap

42-day activity visualization

Color-coded heatmap for daily wallet or automation activity

Stats for Today, This Week, This Month

⚙️ Automation Integrations

Connect your account with:

Make.com

Zapier

n8n

Monday.com

Discord Webhooks

Telegram Bot + Chat ID

Each integration has its own page with setup instructions.

🔔 Notification System

Trigger notifications to:

Discord channels

Telegram groups or users

✨ Modern UI

Clean dashboard design

Hero section with app summary

Integration shortcuts

Interactive, responsive grid layout

📂 Project Structure
/src
 ├── components
 │   ├── HomePage.jsx
 │   ├── Login.jsx
 │   ├── Register.jsx
 │   ├── Dashboard.jsx
 │   ├── AddWallet.jsx
 │   ├── MakeIntegration.jsx
 │   ├── ZapierIntegration.jsx
 │   ├── MondayIntegration.jsx
 │   ├── N8nIntegration.jsx
 │   ├── DiscordIntegration.jsx
 │   ├── TelegramIntegration.jsx
 │
 ├── api.js      // Axios instance
 ├── App.js      // Routing + auth protection
 ├── dashboard.css

🛠️ Tech Stack
Frontend

React.js

React Router

Axios

CSS (custom styles)

Backend

Django + Django REST Framework

JWT Authentication

Hosted on Choreo (development)

🔌 Integrations Overview
Make.com

Send wallet or activity data to Make scenarios.

Zapier

Trigger Zaps based on wallet events.

n8n

Connect automated flows using HTTP triggers from your dashboard.

Monday.com

Send tasks, updates, or wallet logs to Monday boards.

Discord

Use server webhooks to receive real-time alerts.

Telegram

Use a bot + chat ID to receive push notifications.

🚦 How to Run the App Locally
1. Clone the repository
git clone https://github.com/yourusername/airdrop-dashboard.git
cd airdrop-dashboard

2. Install dependencies
npm install

3. Start development server
npm start


The app will open on:
👉 http://localhost:3000

4. Configure Backend URL

Inside api.js, set your Django API base URL.

🔒 Authentication

This app uses JWT authentication.
The user token is stored in localStorage as:

access_token


Protected routes redirect to /login if the token is missing.

🧪 Demo Mode (No Backend Needed)

If the backend is offline, the app seamlessly falls back to:

Demo wallet balances

Demo automation status

This ensures the dashboard always functions visually.

📘 Future Improvements

AI-powered insights for wallet predictions

Dark mode UI

More blockchain support

Custom chart analytics

Exportable reports (PDF/CSV)

👤 Author

Zaibonisha Mohamed
Full-Stack Developer & Automation Engineer
GitHub: https://github.com/Zaibonisha