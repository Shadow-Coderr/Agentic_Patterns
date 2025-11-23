import httpx
import os
from typing import Dict, Any
import logging
from datetime import datetime
from utils.helpers import sanitize_tool_params

logger = logging.getLogger(__name__)


class ToolService:
    def __init__(self):
        self.base_url = os.getenv(
            "TOOLS_API_BASE_URL", "https://singhanahaveliagent.vercel.app"
        )
        self.api_token = os.getenv("TOOLS_API_TOKEN")
        self.client = httpx.AsyncClient(timeout=30.0)

    def _sanitize_params(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Sanitize parameters to ensure they are JSON-serializable.
        Handles protobuf objects, type conversions, and validation.
        """
        try:
            # Use the universal sanitizer from helpers
            sanitized = sanitize_tool_params(params)

            # Additional type conversions for common cases
            if isinstance(sanitized, dict):
                for key, value in sanitized.items():
                    # Convert floats to ints for fields that should be integers
                    if key in [
                        "num_of_adults",
                        "num_of_children",
                        "num_of_rooms",
                        "extra_guest",
                        "age",
                        "num_of_people",
                    ] and isinstance(value, float):
                        sanitized[key] = int(value)

                    # Ensure strings are properly formatted
                    elif isinstance(value, str):
                        sanitized[key] = value.strip()

            return sanitized

        except Exception as e:
            logger.error(f"Error sanitizing params: {e}")
            # Return params as-is if sanitization fails
            return params

    async def call_tool(
        self, tool_name: str, parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Call external tool API with sanitized parameters"""
        try:
            # CRITICAL: Sanitize parameters to prevent serialization errors
            safe_params = self._sanitize_params(parameters)

            url = f"{self.base_url}/{tool_name}"
            headers = {"Content-Type": "application/json"}

            # Add token if provided
            if self.api_token:
                headers["Authorization"] = f"Bearer {self.api_token}"

            logger.info(
                f"Calling tool: {tool_name} with sanitized params: {safe_params}"
            )

            response = await self.client.post(url, json=safe_params, headers=headers)
            response.raise_for_status()
            result = response.json()

            logger.info(f"Tool {tool_name} response: {result}")
            return result

        except httpx.HTTPError as e:
            logger.error(f"HTTP error calling {tool_name}: {str(e)}")
            return {"success": False, "error": f"Failed to call {tool_name}: {str(e)}"}
        except Exception as e:
            logger.error(f"Error calling {tool_name}: {str(e)}", exc_info=True)
            return {"success": False, "error": str(e)}

    async def check_availability(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Check availability - converts DD/MM/YYYY to YYYY-MM-DD format"""
        # Sanitize params first
        params = self._sanitize_params(params)

        # Convert date format for API
        if "check_in" in params and params["check_in"]:
            try:
                # Parse DD/MM/YYYY and convert to YYYY-MM-DD
                check_in_date = datetime.strptime(str(params["check_in"]), "%d/%m/%Y")
                params["check_in"] = check_in_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_in: {params['check_in']}, error: {e}"
                )

        if "check_out" in params and params["check_out"]:
            try:
                check_out_date = datetime.strptime(str(params["check_out"]), "%d/%m/%Y")
                params["check_out"] = check_out_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_out: {params['check_out']}, error: {e}"
                )

        return await self.call_tool("check_availability", params)

    async def create_booking_reservation(
        self, params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Create booking - converts DD/MM/YYYY to YYYY-MM-DD format"""
        # Sanitize params first (CRITICAL FIX for protobuf arrays)
        params = self._sanitize_params(params)

        # Convert date format for API
        if "check_in" in params and params["check_in"]:
            try:
                check_in_date = datetime.strptime(str(params["check_in"]), "%d/%m/%Y")
                params["check_in"] = check_in_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_in: {params['check_in']}, error: {e}"
                )

        if "check_out" in params and params["check_out"]:
            try:
                check_out_date = datetime.strptime(str(params["check_out"]), "%d/%m/%Y")
                params["check_out"] = check_out_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_out: {params['check_out']}, error: {e}"
                )

        return await self.call_tool("create_booking_reservation", params)

    async def create_day_outing_reservation(
        self, params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Create day outing - converts DD/MM/YYYY to YYYY-MM-DD format"""
        # Sanitize params first
        params = self._sanitize_params(params)

        # Convert date format for API
        if "preferred_date" in params and params["preferred_date"]:
            try:
                date = datetime.strptime(str(params["preferred_date"]), "%d/%m/%Y")
                params["preferred_date"] = date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for preferred_date: {params['preferred_date']}, error: {e}"
                )

        # Also handle 'date' field if present
        if "date" in params and params["date"]:
            try:
                date = datetime.strptime(str(params["date"]), "%d/%m/%Y")
                params["date"] = date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for date: {params['date']}, error: {e}"
                )

        return await self.call_tool("create_day_outing_reservation", params)

    async def create_event_inquiry(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        # Handle date fields
        for date_field in ["starting_date", "end_date"]:
            if date_field in params and params[date_field]:
                try:
                    date = datetime.strptime(str(params[date_field]), "%d/%m/%Y")
                    params[date_field] = date.strftime("%Y-%m-%d")
                except Exception as e:
                    logger.warning(
                        f"Date conversion failed for {date_field}: {params[date_field]}, error: {e}"
                    )
        return await self.call_tool("create_event_inquiry", params)

    async def lead_gen(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("lead_gen", params)

    async def human_followup(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("human_followup", params)

    async def confirm_payment_details(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("confirm_payment_details", params)

    async def general_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("general_info", params)

    async def get_all_room_reservations(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("get_all_room_reservations", params)

    async def get_all_day_outing_reservations(
        self, params: Dict[str, Any]
    ) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("get_all_day_outing_reservations", params)

    async def get_all_event_inquiries(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params = self._sanitize_params(params)
        return await self.call_tool("get_all_event_inquiries", params)

    async def check_hourly_availability(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Check hourly availability - converts date/time formats"""
        params = self._sanitize_params(params)

        # Convert date format for API (DD/MM/YYYY to YYYY-MM-DD)
        if "check_in_date" in params and params["check_in_date"]:
            try:
                check_in_date = datetime.strptime(
                    str(params["check_in_date"]), "%d/%m/%Y"
                )
                params["check_in_date"] = check_in_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_in_date: {params['check_in_date']}, error: {e}"
                )

        return await self.call_tool("check_hourly_availability", params)

    async def create_hourly_booking_reservation(
        self, params: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Create hourly booking - converts date/time formats"""
        params = self._sanitize_params(params)

        # Convert date format for API
        if "check_in_date" in params and params["check_in_date"]:
            try:
                check_in_date = datetime.strptime(
                    str(params["check_in_date"]), "%d/%m/%Y"
                )
                params["check_in_date"] = check_in_date.strftime("%Y-%m-%d")
            except Exception as e:
                logger.warning(
                    f"Date conversion failed for check_in_date: {params['check_in_date']}, error: {e}"
                )

        return await self.call_tool("create_hourly_booking_reservation", params)

    async def get_hourly_booking_by_id(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get hourly booking details by ID"""
        params = self._sanitize_params(params)
        return await self.call_tool("get_hourly_booking_by_id", params)

    async def location_info(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Send location info via WhatsApp template"""
        params = self._sanitize_params(params)
        return await self.call_tool("location_info", params)

    async def request_update_or_cancel(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Handle cancellation or update requests - sends email to owner via /send_email endpoint"""
        params = self._sanitize_params(params)
        
        # Extract parameters
        customer_name = params.get("customer_name", "")
        customer_phone = params.get("customer_phone", "")
        booking_type = params.get("booking_type", "")
        request_type = params.get("request_type", "")
        request_details = params.get("request_details", "")
        
        # Build friendly booking type name
        booking_type_friendly = {
            "full-day": "Full-Day Room Booking",
            "hourly-booking": "Hourly Room Booking",
            "day-outing": "Day Outing",
            "enquiry": "Event Enquiry",
        }.get(booking_type, booking_type.title())
        
        # Build email content
        action_text = "CANCEL" if request_type.lower() == "cancel" else "UPDATE"
        subject = f"[{action_text}] {booking_type_friendly} Request - {customer_name}"
        
        body = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
        </head>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333; max-width: 600px; margin: 0 auto; padding: 20px;">
            <div style="background-color: #f8f9fa; border-left: 4px solid #28a745; padding: 20px; margin-bottom: 20px;">
                <h2 style="margin: 0 0 10px 0; color: #28a745;">Booking {action_text} Request</h2>
                <p style="margin: 0; color: #666;">WhatsApp Booking Agent</p>
            </div>
            
            <p>Dear Team,</p>
            <p>A new booking {action_text.lower()} request has been received via WhatsApp:</p>
            
            <div style="background-color: #ffffff; border: 1px solid #dee2e6; border-radius: 5px; padding: 20px; margin: 20px 0;">
                <h3 style="margin-top: 0; color: #28a745; border-bottom: 2px solid #28a745; padding-bottom: 10px;">Customer Details</h3>
                <table style="width: 100%; border-collapse: collapse;">
                    <tr>
                        <td style="padding: 8px 0; font-weight: bold; width: 130px;">Name:</td>
                        <td style="padding: 8px 0;">{customer_name}</td>
                    </tr>
                    <tr>
                        <td style="padding: 8px 0; font-weight: bold;">Phone:</td>
                        <td style="padding: 8px 0;">{customer_phone}</td>
                    </tr>
                    <tr>
                        <td style="padding: 8px 0; font-weight: bold;">Booking Type:</td>
                        <td style="padding: 8px 0;">{booking_type_friendly}</td>
                    </tr>
                </table>
            </div>
            
            <div style="background-color: #fff3cd; border: 1px solid #ffc107; border-radius: 5px; padding: 15px; margin: 20px 0;">
                <p style="margin: 0; font-weight: bold; color: #856404;">Request Type: {request_type.upper()}</p>
            </div>
            
            <div style="background-color: #ffffff; border: 1px solid #dee2e6; border-radius: 5px; padding: 20px; margin: 20px 0;">
                <h3 style="margin-top: 0; color: #28a745; border-bottom: 2px solid #28a745; padding-bottom: 10px;">Request Details</h3>
                <p style="margin: 0; white-space: pre-wrap;">{request_details}</p>
            </div>
            
            <div style="background-color: #d1ecf1; border-left: 4px solid #17a2b8; padding: 15px; margin: 20px 0;">
                <p style="margin: 0; color: #0c5460;">
                    <strong>⚠️ Action Required:</strong> Please contact the customer at <strong>{customer_phone}</strong> to process this request.
                </p>
            </div>
            
            <div style="margin-top: 30px; padding-top: 20px; border-top: 1px solid #dee2e6;">
                <p style="margin: 0; color: #999; font-size: 12px; font-style: italic;">
                    This is an automated request from the WhatsApp booking agent.
                </p>
            </div>
        </body>
        </html>
        """
                # Call existing /send_email endpoint instead
                
        email_params = {
            "to_email": os.getenv("OWNER_EMAIL"),
            "subject": subject,
            "body": body,
        }
        
        return await self.call_tool("send_email", email_params)

    async def close(self):
        await self.client.aclose()
