# WhatsApp Reservation Agent

AI-powered WhatsApp chatbot for hotel reservations using Claude AI and Twilio.

## Features

- 🤖 Natural language processing with Claude AI
- 📱 WhatsApp integration via Twilio
- 🏨 Complete hotel reservation system for Singhana Haveli, Hyderabad
- 💾 Conversation memory and logging
- 🔧 18 integrated tools for bookings, day outings, events, and more
- 📊 Analytics and conversation tracking
- 💰 Smart pricing with negotiable rates

## Hotel Information

- **Name:** Singhana Haveli, Dhola Ri Dhani
- **Location:** Hyderabad
- **Website:** https://singhanahaveli.vercel.app
- **Brochure:** [View Brochure](https://drive.google.com/file/d/1T8vrXG4-r5w5S8AFc50hJi6xet8GYP3-/view?usp=sharing)

## Prerequisites

- Python 3.9+
- PostgreSQL database
- Twilio account with WhatsApp enabled
- Anthropic API key (Claude)
- Your existing tools API deployed at https://singhanahaveliagent.vercel.app

## Installation

1. **Clone the repository:**
```bash
cd whatsapp-agent
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up PostgreSQL database:**
```bash
# Create database
createdb whatsapp_agent

# Or using psql
psql -U postgres
CREATE DATABASE whatsapp_agent;
```

5. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env with your credentials
```

Required environment variables:
```
DATABASE_URL=postgresql://user:password@localhost:5432/whatsapp_agent
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
ANTHROPIC_API_KEY=your_anthropic_api_key
TOOLS_API_BASE_URL=https://singhanahaveliagent.vercel.app
```

## Running the Server

**Development mode:**
```bash
python server.py
```

**Production mode:**
```bash
uvicorn server:app --host 0.0.0.0 --port 8000
```

The server will start on `http://0.0.0.0:8000`

## Twilio Webhook Setup

1. Go to Twilio Console > Messaging > Settings > WhatsApp Sandbox
2. Set webhook URL: `https://your-domain.com/webhook`
3. Method: POST
4. Save configuration

For local testing with ngrok:
```bash
ngrok http 8000
# Use the ngrok URL: https://xxxxx.ngrok.io/webhook
```

## API Endpoints

### Core Endpoints

- `POST /webhook` - WhatsApp webhook (receives messages)
- `GET /` - Health check
- `GET /health` - Health status

### Management Endpoints

- `POST /send-message` - Send manual WhatsApp message
- `GET /conversations/{phone_number}` - Get conversation history
- `GET /tool-calls/{phone_number}` - Get tool call logs
- `GET /stats` - System statistics
- `DELETE /conversations/{phone_number}` - Delete conversation data

**Available Rooms:**
- **Deluxe (DLX):** ₹3,799 - ₹6,106/night (incl. GST & fees)
- **Premium Twin (PRE):** ₹4,595 - ₹6,584/night (incl. GST & fees)
- **Family (FAM):** ₹7,777 - ₹9,841/night (incl. GST & fees)

**Rate Plans:**
- **ROM:** Rooms Only (includes activities, 24h free cancellation)
- **ROB:** Room + Breakfast (includes breakfast + activities, 24h free cancellation)
- **RBL:** Room + Breakfast & Lunch/Dinner (includes all meals + activities, 24h free cancellation)

**Payment Options:**
- **token:** Pay token amount to hold reservation (Default)
- **free:** No payment required (VIP/special cases only)

**Pricing Strategy:**
- Agent quotes maximum rates initially
- Can negotiate down to minimum rates based on guest budget
- Flexible pricing to secure bookings

## Available Tools

The agent can use these 18 tools:

**Room Booking:**
- `check_availability` - Check room availability
- `create_booking_reservation` - Create room booking
- `update_room_reservation` - Update booking
- `delete_room_reservation` - Cancel booking
- `get_all_room_reservations` - List all bookings

**Day Outing:**
- `create_day_outing_reservation` - Create day outing
- `update_day_outing_reservation` - Update day outing
- `delete_day_outing_reservation` - Cancel day outing
- `get_all_day_outing_reservations` - List day outings

**Events:**
- `create_event_inquiry` - Create event inquiry
- `update_event_inquiry` - Update event inquiry
- `delete_event_inquiry` - Delete event inquiry
- `get_all_event_inquiries` - List event inquiries

**General:**
- `lead_gen` - Generate lead
- `human_followup` - Schedule human callback
- `confirm_payment_details` - Check payment status
- `general_info` - Send hotel info & brochure
- `room_info` - Send room details

## Example Conversations

**Room Booking:**
```
User: Hi, I need a room for 2 adults from 15/03/2024 to 17/03/2024
Agent: Hello! I'd be happy to help you find a room. Let me check availability...
[Agent checks availability and provides options]
Agent: Great! We have rooms available. May I have your name and phone number to proceed?
User: My name is Rahul, phone is +919876543210
Agent: Thank you Rahul! [Creates booking and sends payment link]
```

**Day Outing:**
```
User: I want to book a day outing for my family
Agent: Wonderful! How many adults and children, and which date?
User: 4 adults and 2 kids on 20/03/2024, morning shift
Agent: [Processes and creates day outing reservation]
```

## Database Schema

**Tables:**
- `conversations` - Conversation tracking
- `messages` - All messages (inbound/outbound)
- `tool_calls` - Tool execution logs
- `agent_memory` - User preferences and context

## Monitoring & Logs

View logs:
```bash
tail -f server.log
```

Check statistics:
```bash
curl http://localhost:8000/stats
```

## Troubleshooting

**Database connection issues:**
- Verify PostgreSQL is running: `pg_isready`
- Check DATABASE_URL in .env
- Ensure database exists: `psql -l`

**Twilio webhook not receiving:**
- Check webhook URL is publicly accessible
- Verify Twilio webhook configuration
- Check server logs for errors

**Tool calls failing:**
- Verify TOOLS_API_BASE_URL is correct
- Check API is accessible: `curl https://singhanahaveliagent.vercel.app/health`
- Review tool_calls table for error messages

## Production Deployment

**Using Docker:**
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Using systemd:**
```ini
[Unit]
Description=WhatsApp Agent
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/whatsapp-agent
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/uvicorn server:app --host 0.0.0.0 --port 8000

[Install]
WantedBy=multi-user.target
```

**Using Heroku:**
```bash
# Create Procfile
echo "web: uvicorn server:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
```

## Security Best Practices

1. **Never commit .env file** - Keep credentials secret
2. **Use environment variables** - For all sensitive data
3. **Enable HTTPS** - In production
4. **Validate inputs** - Sanitize user data
5. **Rate limiting** - Prevent abuse
6. **Monitor logs** - Track suspicious activity

## Support

For issues or questions:
- Check logs: `tail -f server.log`
- Review conversation history: `GET /conversations/{phone_number}`
- Check tool calls: `GET /tool-calls/{phone_number}`

## License

MIT License - Feel free to modify and use for your projects.