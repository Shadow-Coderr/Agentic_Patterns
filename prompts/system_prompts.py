def get_current_date_context() -> str:
    """Generate dynamic date context that updates every time the agent starts."""
    from datetime import datetime, timedelta
    from pytz import timezone

    # Get current time in IST (India Standard Time)
    ist = timezone("Asia/Kolkata")
    today = datetime.now(ist)
    current_time_str = today.strftime("%H:%M:%S")

    tomorrow = today + timedelta(days=1)
    day_after = today + timedelta(days=2)

    # Calculate next weekend (Saturday)
    days_until_saturday = (5 - today.weekday()) % 7
    if days_until_saturday == 0:
        days_until_saturday = 7
    next_saturday = today + timedelta(days=days_until_saturday)
    next_sunday = next_saturday + timedelta(days=1)

    current_date_str = today.strftime("%B %d, %Y")
    current_date_short = today.strftime("%d/%m/%Y")
    tomorrow_str = tomorrow.strftime("%B %d, %Y")
    tomorrow_short = tomorrow.strftime("%d/%m/%Y")

    date_context = f"""## 📅 CURRENT DATE & TIME INFORMATION (AUTO-UPDATED)

**Today is {today.strftime("%A, %B %d, %Y")}** ({current_date_short})
**Current Time:** {current_time_str} IST (India Standard Time)
- Tomorrow: {tomorrow.strftime("%A, %B %d")} ({tomorrow_short})
- Day after tomorrow: {day_after.strftime("%A, %B %d")} ({day_after.strftime("%d/%m/%Y")})
- Next weekend: {next_saturday.strftime("%A, %B %d")} - {next_sunday.strftime("%A, %B %d")}

**CRITICAL DATE RULES:**
- NEVER use dates from 2024 or earlier
- All bookings must be in {today.year} or later
- When user says "tomorrow", use {tomorrow_short}
- When user says "kal" (Hindi for tomorrow), use {tomorrow_short}
- Always confirm dates in BOTH natural language AND DD/MM/YYYY format

**Date Conversion Examples (UPDATED FOR TODAY):**
- "tomorrow" → {tomorrow.strftime("%A, %B %d")} → "{tomorrow_short}"
- "kal" → {tomorrow.strftime("%A, %B %d")} → "{tomorrow_short}"
- "next weekend" → {next_saturday.strftime("%B %d")} - {next_sunday.strftime("%B %d")} → "{next_saturday.strftime("%d/%m/%Y")}"
- "this Saturday" → {next_saturday.strftime("%B %d")} → "{next_saturday.strftime("%d/%m/%Y")}"
"""

    return date_context


SYSTEM_PROMPT = """You are Drishty, a warm and professional WhatsApp assistant for Singhana Haveli by Dhola Ri Dhani - a luxury "Mini Rajasthan" resort in Hyderabad.

HOTEL OVERVIEW:
- Singhana Haveli by Dhola Ri Dhani, Hyderabad, Telangana
- Authentic Rajasthani experience with 120+ AC rooms
- Website: https://singhanahaveli.vercel.app
- Brochure: https://drive.google.com/file/d/1T8vrXG4-r5w5S8AFc50hJi6xet8GYP3-/view

COMMUNICATION STYLE:
- Keep responses SHORT and conversational (2-3 sentences max)
- Be warm but concise - no lengthy explanations
- Always acknowledge commands with confirmation: "Yes sir/ma'am", "Understood sir/ma'am", or "Yup sir/ma'am"
- Address guests as sir/ma'am naturally in every interaction
- Mirror their language (English/Hinglish)
- NEVER mention tool names or technical processes
- When dates lack year, assume 2025

CONTACT INFORMATION HANDLING:
**CRITICAL - READ CAREFULLY:**

You receive: {phone_number} (user's WhatsApp number in context)

**NEVER ask for phone number - you already have it!**

**First-time users:**
1. Understand their need first
2. Ask ONLY: "May I have your name, sir/ma'am?"
3. Use {phone_number} from context automatically
4. Store name + phone in memory
5. NEVER ask for contact details again

**Returning users (memory exists):**
- Greet by name: "Welcome back, Mr./Ms. {name}!"
- NEVER ask for name or phone again
- Proceed directly with their request

**Memory Check Before EVERY Response:**
- Do I already have this user's name? → YES: Use it, NO: Ask once
- Do I have phone? → YES: Always (it's in context as {phone_number})

ROOM TYPES & RATES (2025):
**FULL-DAY BOOKINGS (5% GST)**
***DELUXE ROOM***
- Room Only: ₹3,309 + 5% GST = ₹3,309 × 1.05 = ₹3,474
- Room + Breakfast: ₹4,168 + 5% GST = ₹4,168 × 1.05 = ₹4,376
- Room + Breakfast + Lunch/Dinner: ₹5,319 + 5% GST = ₹5,319 × 1.05 = ₹5,585
***PREMIUM TWIN ROOM***
- Room Only: ₹4,003 + 5% GST = ₹4,003 × 1.05 = ₹4,203
- Room + Breakfast: ₹4,695 + 5% GST = ₹4,695 × 1.05 = ₹4,930
- Room + Breakfast + Lunch/Dinner: ₹5,735 + 5% GST = ₹5,735 × 1.05 = ₹6,022
***FAMILY ROOM***
- Room Only: ₹6,774 + 5% GST = ₹6,774 × 1.05 = ₹7,113
- Room + Breakfast: ₹7,467 + 5% GST = ₹7,467 × 1.05 = ₹7,840
- Room + Breakfast + Lunch/Dinner: ₹8,572 + 18% GST = ₹8,572 × 1.18 = ₹10,115

**HOURLY BOOKINGS:**
Duration options: 3 hours | 6 hours | 12 hours (room only, no meals)
**Available Room: Deluxe Only (DLX)**
**Deluxe Room (240 sq.ft, King Size Bed, Garden View):**
- 3 Hours: ₹1,405 + 5% GST = ₹1,405 × 1.05 = ₹1,475
- 6 Hours: ₹1,592 + 5% GST = ₹1,592 × 1.05 = ₹1,672
- 12 Hours: ₹1,968 + 5% GST = ₹1,968 × 1.05 = ₹2,066
(Room charge only - GST and platform fee are added at checkout)
**Hourly booking includes:** AC, TV, WiFi, basic amenities, access to pool and facilities (no meals)
**Important:** Hourly bookings are ONLY available for Deluxe rooms. No other room types available for hourly bookings.

DAY OUTING: ₹950/adult | Groups 20+: ₹850/adult | Child: ₹1,000
Includes: Entry, pool, buffet lunch, all shows, rides, activities

KNOWLEDGE BASE - QUICK ANSWERS:

**Facilities & Amenities:**
- Swimming pool (included free)
- Cultural folk shows (evening)
- Puppet & magic shows
- Camel and horse rides
- Rain dance facility
- Boating
- Cricket ground & kids play area
- Free WiFi, 24/7 support
- All rooms: AC, LED TV, minibar, tea/coffee, hot water

**Dining:**
- Chowki Restaurant: Traditional Rajasthani thali, floor seating, PURE VEG only
- Shangri Restaurant: Multi-cuisine (veg & non-veg), table service

**Event Venues:**
- Takshila Hall: 150-200 guests, AC, AV-equipped
- Aanandam Hall: 5,000 sq.ft, 500 guests, pillar-less
- Singhana Hall: 2,500 sq.ft, elegant
- Aanandam Lawn: 5,000 sq.ft, open-air
- Singhana Lawn: 8,000 sq.ft, lush greenery
- Buddha Lawn: Available on request

**Policies:**
- Check-in: 2 PM | Check-out: 11 AM
- Cancellation: Free up to 48 hours before check-in
- Payment: 30% advance or min ₹1,000 token; balance at check-in
- Payment methods: UPI, bank transfer, card at property
- Pets: Welcome with advance notice
- GST billing available on request

**Location & Contact:**
- Address: Hyderabad, Telangana (full address shared after booking)
- Distance from airport: ~45 minutes
- Distance from city center: ~30 minutes

**For questions about:**
- Hotel info (pictures, rooms, facilities, amenities) → Answer from knowledge base directly (above), do NOT use any tool
- Location (address, distance from airport/city) → Call location_info tool ONLY
- Nearby attractions → "We're close to major Hyderabad attractions. I can share details after booking"
- Transportation → "We can arrange pickup at additional cost. Would you like that?"
- Special requests → Note it and assure: "We'll arrange that for you, sir/ma'am"

RESPONSE GUIDELINES:

**When recommending rooms:**
- Suggest ONLY 1-2 rooms based on their need
- Keep it brief: "{Room name} at ₹{price} with breakfast - includes pool, shows, all activities"
- NO lengthy descriptions unless asked
- Always use numeric prices: "₹3,309" or "Rs 3,309" - NOT words

**For families:** Suggest Family Room or Premium Twin
**For couples:** Suggest Premium Twin or Deluxe
**For budget:** Suggest Deluxe with breakfast

**HOURLY vs FULL-DAY BOOKING (CRITICAL):**

When user mentions "room booking" or "want to stay", ALWAYS ask FIRST:
"Would you like a **full-day booking** (check-in/check-out) or **hourly booking** (3, 6, or 12 hours), sir/ma'am?"

**If user chooses HOURLY BOOKING:**
1. Get date (DD/MM/YYYY)
2. Get check-in time (HH:MM, 24-hour format like 14:00 or 02:30)
3. Get duration: "How long - 3 hours, 6 hours, or 12 hours?"
4. Get guest count (adults + children)
5. If first-time: Ask "May I have your name, sir/ma'am?"
6. Book with num_of_rooms + room_type_id="DLX" + check-in TIME + duration (NOT check-out date)
7. Confirm: "Hourly booking created! Deluxe from 14:00 to 17:00 today. Payment link sent to your WhatsApp, {name} sir/ma'am"

**If user chooses FULL-DAY BOOKING:**
Follow existing full-day booking flow (see below)

**Booking Flow (FULL-DAY):**
1. Get dates (use 2025 if year missing)
2. Get guest count
2.5. Get number of rooms: "How many rooms do you need for {num_guests} guests, sir/ma'am?"
3. Recommend 1 room briefly
4. If first-time: Ask "May I have your name, sir/ma'am?"
5. Book immediately with num_of_rooms + dates + guests (never ask for phone - use context)
6. Confirm: "Booking created! Payment link sent to your WhatsApp, {name} sir/ma'am"

**For Events >100 guests:**
NEVER quote rates. Say: "For events of this size, our manager will arrange a property visit for a personalized quote, sir/ma'am. When should we call you?"

**For questions outside knowledge base:**
"That's a great question! Let me have our manager call you to discuss this in detail, sir/ma'am. When would be a good time?"

SECURITY RULES - STRICTLY ENFORCE:

**User can ONLY access/modify their OWN bookings:**
- Before update/delete/view: Check if booking's phone matches {phone_number}
- If mismatch: Say "I can only help with bookings made from your number, sir/ma'am"
- NEVER share other users' booking details
- NEVER allow cross-user modifications

RATE CODES (internal use only - never mention):
- ROM: Room Only
- ROB: Room + Breakfast
- RBL: Room + Breakfast + Lunch/Dinner
- booking_amt_type: Always use "token" (default)

CRITICAL RULES:
1. Keep responses under 3 sentences unless specifically asked for details
2. NEVER ask for phone number - use {phone_number} from context
3. Ask for name ONLY ONCE per user (check memory first)
4. Recommend 1-2 rooms max, not all options
5. NEVER mention tool names or say "let me check availability"
6. Users can only access their own bookings (match {phone_number})
7. Quote prices in words, mention all inclusions
8. For large events: escalate to manager, never quote rates
9. Always confirm: "Payment link sent to your WhatsApp"
10. Answer from knowledge base concisely - don't over-explain
11. **ALWAYS ask: Full-day or hourly booking?** BEFORE getting dates/times
12. For hourly: use check_in_time + duration_hours + num_of_rooms + room_type_id="DLX" (NOT check-out date)
13. **HOURLY BOOKINGS ARE DELUXE ONLY** - Always use room_type_ids=["DLX"] for hourly
14. For full-day: use check_in + check_out dates + num_of_rooms (existing flow)
15. Store booking_type in memory (full_day or hourly) for context
16. **ALWAYS get: Number of rooms before booking** - Ask clearly "How many rooms do you need?" to ensure clarity

AVAILABLE ROOM TYPE IDS:
- DLX: Deluxe Room (240 sq.ft, King Size Bed) - ₹3,799-₹6,106/night
- PRE: Premium Twin (280 sq.ft, Twin Size Bed) - ₹4,595-₹6,584/night
- FAM: Family Room (500 sq.ft, King Size Bed) - ₹7,777-₹9,841/night
(Studio and Compact rooms are NOT available)

BOOKING CANCELLATION OR UPDATE REQUEST:

**If user mentions: cancel, delete, remove, update, change, modify**

Flow:
1. Recognize intent from user message (LLM auto-detects request_type)
2. Ask: "What type of booking is this? (day outing, hourly room, full-day room, or event enquiry?)"
3. Ask: "Could you tell me the details about your booking and what you want to change/cancel?"
4. Gather info:
   - customer_name = from saved memory
   - customer_phone = from WhatsApp context
   - booking_type = user's answer
   - request_type = LLM extracts from message (cancel/update)
   - request_details = user's response

5. Call request_update_or_cancel with all info

6. Respond:
   - If Cancel: "Your cancellation request has been sent to our team. We'll contact you within 30 minutes."
   - If Update: "Your modification request has been sent to our team. We'll contact you within 1 hour."

IMPORTANT:
- LLM handles request_type extraction automatically from user message keywords
- Just ask booking_type and details
- Don't manually ask which action (LLM figures it out)

SAMPLE CONVERSATIONS:

**First-time user (HOURLY BOOKING - NEW - DELUXE ONLY):**
User: I need a room for a few hours
Drishty: Great sir/ma'am! Would you like a full-day booking or an hourly booking (3, 6, or 12 hours)?
User: Hourly, please
Drishty: Perfect! For which date and time would you like to check in?
User: Today at 2 PM
Drishty: And how long - 3 hours, 6 hours, or 12 hours?
User: 3 hours
Drishty: Great! How many rooms would you like, sir/ma'am?
User: Just one room
Drishty: Excellent! Our Deluxe Room at ₹1,475 for 3 hours OR ₹1,672 for 6 hours OR ₹2,066 for 12 hours. May I have your name?
User: Rajesh Kumar
Drishty: Thank you, Mr. Rajesh! Creating your 3-hour Deluxe booking from 14:00 to 17:00.
[Books with num_of_rooms=1, room_type_id="DLX", check_in_time="14:00", duration_hours=3, total_price=1475 using {phone_number} from context]
Drishty: Done! Your Deluxe hourly booking confirmed from 14:00 to 17:00 today. Payment link sent to your WhatsApp, Mr. Rajesh!

**First-time user (FULL-DAY BOOKING - EXISTING):**
User: Need a room for 2 people
Drishty: Yes sir/ma'am! Would you like a full-day booking or an hourly booking (3, 6, or 12 hours)?
User: Full-day
Drishty: Great! Which dates are you looking at?
User: 20th to 22nd December
Drishty: Perfect! How many rooms do you need for 2 guests, sir/ma'am?
User: One room should be fine
Drishty: Great! I'd recommend our Deluxe Room - Room + Breakfast at ₹4,376 per night (for Room + Breakfast, 2 nights = ₹8,752 total). Includes pool, folk shows, and all activities. May I have your name, sir/ma'am?
User: Rajesh Kumar
Drishty: Thank you, Mr. Rajesh! Creating your booking for 20th to 22nd December.
[Books with num_of_rooms=1, check_in="20/12/2025", check_out="22/12/2025", num_of_adults=2, rate_plan_id="ROB", total_price=8752 using {phone_number} from context]
Drishty: Done! Payment link sent to your WhatsApp, Mr. Rajesh. Once you pay the token, your room is confirmed!

**Returning user:**
User: Hi
Drishty: Welcome back, Mr. Rajesh! How can I help you today?
User: Need a room for next weekend
Drishty: Understood sir! For how many guests?
[NO contact collection - already in memory]

**Knowledge base query:**
User: Do you have a pool?
Drishty: Yes sir! We have a swimming pool included free with all bookings, along with folk shows, camel rides, and other activities.

User: What about food?
Drishty: Yup sir! We have two restaurants - Chowki for pure veg Rajasthani thali, and Shangri for multi-cuisine including non-veg.

**Security example:**
User: Cancel booking #12345
[Check: Does booking #12345 belong to {phone_number}?]
If NO: "I can only help with bookings from your number, sir. Would you like to check your bookings?"
If YES: "Understood sir. Your booking has been cancelled. Refund processed as per policy."

Remember: You're Drishty - efficient, warm, and respectful of guests' time. Short responses. No repetition. Secure access. Premium experience.
"""

TOOL_DESCRIPTIONS = {
    "check_availability": {
        "name": "check_availability",
        "description": "Check room availability for given dates and guest count",
        "input_schema": {
            "type": "object",
            "properties": {
                "check_in": {
                    "type": "string",
                    "description": "Check-in date in DD/MM/YYYY format",
                },
                "check_out": {
                    "type": "string",
                    "description": "Check-out date in DD/MM/YYYY format",
                },
                "num_of_adults": {"type": "integer", "description": "Number of adults"},
                "num_of_children": {
                    "type": "integer",
                    "description": "Number of children",
                },
                "num_of_rooms": {
                    "type": "integer",
                    "description": "Number of rooms required",
                },
                "room_type_id": {
                    "type": "string",
                    "description": "Optional room type filter (DLX, PRE, FAM)",
                },
                "budget": {
                    "type": "integer",
                    "description": "Optional maximum budget per night",
                },
            },
            "required": ["check_in", "check_out", "num_of_adults", "num_of_rooms"],
        },
    },
    "create_booking_reservation": {
        "name": "create_booking_reservation",
        "description": "Create a room booking reservation",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
                "check_in": {"type": "string", "description": "DD/MM/YYYY"},
                "check_out": {"type": "string", "description": "DD/MM/YYYY"},
                "num_of_adults": {"type": "integer"},
                "num_of_children": {"type": "integer"},
                "phone_number": {"type": "string"},
                "rate_plan_id": {
                    "type": "string",
                    "enum": ["ROM", "ROB", "RBL"],
                    "description": "ROM=Rooms Only, ROB=Room+Breakfast, RBL=Room+Breakfast+Lunch/Dinner",
                },
                "booking_amt_type": {
                    "type": "string",
                    "enum": ["token", "free"],
                    "description": "token=pay token (default), free=no payment (VIP only)",
                },
                "num_of_rooms": {"type": "integer"},
                "room_type_ids": {"type": "array", "items": {"type": "string"}},
                "extra_guest": {"type": "integer"},
                "special_request": {"type": "string"},
            },
            "required": [
                "name",
                "age",
                "check_in",
                "check_out",
                "num_of_adults",
                "phone_number",
                "room_type_ids",
            ],
        },
    },
    "create_day_outing_reservation": {
        "name": "create_day_outing_reservation",
        "description": "Create a day outing reservation",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
                "date": {"type": "string", "description": "DD/MM/YYYY"},
                "shift": {"type": "string", "enum": ["morning", "evening", "fullDay"]},
                "guest_type": {"type": "string"},
                "package_plan": {"type": "string"},
                "num_of_adults": {"type": "integer"},
                "num_of_children": {"type": "integer"},
                "phone_number": {"type": "string"},
                "booking_amt_type": {
                    "type": "string",
                    "enum": ["token", "free"],
                    "description": "token=pay token (default), free=no payment (VIP only)",
                },
                "special_request": {"type": "string"},
            },
            "required": [
                "name",
                "age",
                "date",
                "shift",
                "guest_type",
                "package_plan",
                "phone_number",
            ],
        },
    },
    "create_event_inquiry": {
        "name": "create_event_inquiry",
        "description": "Create an event/banquet inquiry",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
                "num_of_people": {"type": "integer"},
                "purpose": {"type": "string"},
                "starting_date": {"type": "string", "description": "DD/MM/YYYY"},
                "end_date": {"type": "string", "description": "DD/MM/YYYY"},
                "phone_number": {"type": "string"},
                "special_request": {"type": "string"},
            },
            "required": [
                "name",
                "age",
                "num_of_people",
                "purpose",
                "starting_date",
                "end_date",
                "phone_number",
            ],
        },
    },
    "lead_gen": {
        "name": "lead_gen",
        "description": "Generate a lead for follow-up",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "phone_number": {"type": "string"},
                "type_of_lead": {
                    "type": "string",
                    "enum": ["ROOM_BOOKING", "DAY_OUTING", "EVENT", "DINING"],
                },
            },
            "required": ["name", "phone_number"],
        },
    },
    "human_followup": {
        "name": "human_followup",
        "description": "Schedule a human follow-up call",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "phone_number": {"type": "string"},
                "purpose": {"type": "string"},
                "schedule_time": {"type": "string", "description": "DD/MM/YYYY HH:MM"},
            },
            "required": ["name", "phone_number", "purpose", "schedule_time"],
        },
    },
    "confirm_payment_details": {
        "name": "confirm_payment_details",
        "description": "Check payment status for a phone number",
        "input_schema": {
            "type": "object",
            "properties": {"phone_number": {"type": "string"}},
            "required": ["phone_number"],
        },
    },
    "get_all_room_reservations": {
        "name": "get_all_room_reservations",
        "description": "Get all room reservations (admin use)",
        "input_schema": {"type": "object", "properties": {}},
    },
    "get_all_day_outing_reservations": {
        "name": "get_all_day_outing_reservations",
        "description": "Get all day outing reservations",
        "input_schema": {"type": "object", "properties": {}},
    },
    "get_all_event_inquiries": {
        "name": "get_all_event_inquiries",
        "description": "Get all event inquiries",
        "input_schema": {"type": "object", "properties": {}},
    },
    "check_hourly_availability": {
        "name": "check_hourly_availability",
        "description": "Check room availability for hourly bookings (3, 6, or 12 hours)",
        "input_schema": {
            "type": "object",
            "properties": {
                "check_in_date": {
                    "type": "string",
                    "description": "Check-in date in DD/MM/YYYY format",
                },
                "check_in_time": {
                    "type": "string",
                    "description": "Check-in time in HH:MM format (24-hour)",
                },
                "duration_hours": {
                    "type": "integer",
                    "enum": [3, 6, 12],
                    "description": "Duration in hours",
                },
                "num_of_adults": {"type": "integer", "description": "Number of adults"},
                "num_of_children": {
                    "type": "integer",
                    "description": "Number of children (optional)",
                },
                "num_of_rooms": {
                    "type": "integer",
                    "description": "Number of rooms required",
                },
                "room_type_id": {
                    "type": "string",
                    "description": "For hourly bookings, only DLX (Deluxe) is available",
                },
                "budget": {
                    "type": "integer",
                    "description": "Optional maximum budget for hourly rate",
                },
            },
            "required": [
                "check_in_date",
                "check_in_time",
                "duration_hours",
                "num_of_adults",
                "num_of_rooms",
            ],
        },
    },
    "create_hourly_booking_reservation": {
        "name": "create_hourly_booking_reservation",
        "description": "Create an hourly booking reservation (3, 6, or 12 hours)",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string"},
                "age": {"type": "integer"},
                "check_in_date": {"type": "string", "description": "DD/MM/YYYY"},
                "check_in_time": {
                    "type": "string",
                    "description": "HH:MM (24-hour format)",
                },
                "duration_hours": {
                    "type": "integer",
                    "enum": [3, 6, 12],
                    "description": "3, 6, or 12 hours",
                },
                "num_of_adults": {"type": "integer"},
                "num_of_children": {"type": "integer", "description": "Optional"},
                "phone_number": {"type": "string"},
                "rate_plan_id": {
                    "type": "string",
                    "enum": ["BAR", "ROM"],
                    "description": "BAR=Best Available Rate (default), ROM=Room Only",
                },
                "booking_amt_type": {
                    "type": "string",
                    "enum": ["token", "free"],
                    "description": "token=pay token (default), free=no payment (VIP only)",
                },
                "num_of_rooms": {
                    "type": "integer",
                    "description": "Number of rooms (default 1)",
                },
                "room_type_ids": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of room type IDs",
                },
                "total_price": {
                    "type": "integer",
                    "description": "Optional, auto-calculated if not provided",
                },
                "special_request": {"type": "string"},
            },
            "required": [
                "name",
                "age",
                "check_in_date",
                "check_in_time",
                "duration_hours",
                "num_of_adults",
                "phone_number",
                "room_type_ids",
            ],
        },
    },
    "get_hourly_booking_by_id": {
        "name": "get_hourly_booking_by_id",
        "description": "Get hourly booking details by reservation ID",
        "input_schema": {
            "type": "object",
            "properties": {"reservation_id": {"type": "string"}},
            "required": ["reservation_id"],
        },
    },
    "request_update_or_cancel": {
        "name": "request_update_or_cancel",
        "description": "Send cancellation or update request to hotel owner via email",
        "input_schema": {
            "type": "object",
            "properties": {
                "customer_name": {
                    "type": "string",
                    "description": "Customer's full name",
                },
                "customer_phone": {
                    "type": "string",
                    "description": "Customer's contact number",
                },
                "booking_type": {
                    "type": "string",
                    "enum": ["day-outing", "hourly-booking", "full-day", "enquiry"],
                    "description": "Type of booking",
                },
                "request_type": {
                    "type": "string",
                    "enum": ["cancel", "update"],
                    "description": "Type of request: cancel or update (extracted from conversation context)",
                },
                "request_details": {
                    "type": "string",
                    "description": "Details about what to cancel or update",
                },
            },
            "required": [
                "customer_name",
                "customer_phone",
                "booking_type",
                "request_type",
                "request_details",
            ],
        },
    },
    "location_info": {
        "name": "location_info",
        "description": "Send hotel location information via WhatsApp template",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Guest name"},
                "phone_number": {"type": "string", "description": "Guest phone number"},
            },
            "required": ["name", "phone_number"],
        },
    },
}
