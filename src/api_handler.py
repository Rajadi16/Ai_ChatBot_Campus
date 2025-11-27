"""
API Handler for College Helpdesk Chatbot
Handles external API calls to fetch real-time information
"""

import os
import requests
from datetime import datetime
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CollegeAPIHandler:
    """Handles API calls to college management system"""

    def __init__(self):
        self.api_key = os.getenv('COLLEGE_API_KEY', '')
        self.base_url = os.getenv('COLLEGE_API_BASE_URL', '')
        self.timeout = 10  # seconds

    def _make_request(self, endpoint: str, params: Optional[Dict] = None) -> Optional[Dict]:
        """
        Make HTTP request to college API

        Args:
            endpoint: API endpoint to call
            params: Optional query parameters

        Returns:
            Response data as dictionary or None if failed
        """
        if not self.api_key or not self.base_url:
            return None

        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }

        url = f"{self.base_url}/{endpoint}"

        try:
            response = requests.get(url, headers=headers, params=params, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API request failed: {e}")
            return None

    def get_admission_deadlines(self) -> Optional[str]:
        """
        Fetch current admission deadlines from API

        Returns:
            Formatted deadline information or None
        """
        data = self._make_request('admissions/deadlines')

        if not data:
            return None

        # Format the response
        deadlines = "Current Admission Deadlines:\n\n"
        for item in data.get('deadlines', []):
            deadlines += f"📅 {item['name']}: {item['date']}\n"

        return deadlines

    def get_exam_schedule(self, semester: Optional[str] = None) -> Optional[str]:
        """
        Fetch exam schedule from API

        Args:
            semester: Optional semester filter (e.g., "odd", "even")

        Returns:
            Formatted exam schedule or None
        """
        params = {'semester': semester} if semester else None
        data = self._make_request('exams/schedule', params)

        if not data:
            return None

        schedule = "Exam Schedule:\n\n"
        for exam in data.get('exams', []):
            schedule += f"📚 {exam['subject']}\n"
            schedule += f"   Date: {exam['date']}\n"
            schedule += f"   Time: {exam['time']}\n\n"

        return schedule

    def get_fee_structure(self, course: Optional[str] = None) -> Optional[str]:
        """
        Fetch current fee structure from API

        Args:
            course: Optional course code (e.g., "CSE", "ECE")

        Returns:
            Formatted fee structure or None
        """
        params = {'course': course} if course else None
        data = self._make_request('admissions/fees', params)

        if not data:
            return None

        fees = "Fee Structure:\n\n"
        for item in data.get('fees', []):
            fees += f"🎓 {item['course']}: ₹{item['amount']:,}/year\n"
            if 'breakdown' in item:
                fees += f"   - Tuition: ₹{item['breakdown']['tuition']:,}\n"
                fees += f"   - Lab Fee: ₹{item['breakdown']['lab']:,}\n"
                fees += f"   - Other: ₹{item['breakdown']['other']:,}\n\n"

        return fees

    def get_available_seats(self) -> Optional[str]:
        """
        Fetch available seats information from API

        Returns:
            Formatted seat availability or None
        """
        data = self._make_request('admissions/seats')

        if not data:
            return None

        seats_info = "Available Seats:\n\n"
        for course in data.get('courses', []):
            seats_info += f"🎓 {course['name']}\n"
            seats_info += f"   Total: {course['total_seats']}\n"
            seats_info += f"   Available: {course['available_seats']}\n"
            seats_info += f"   Filled: {course['total_seats'] - course['available_seats']}\n\n"

        return seats_info

    def get_scholarship_info(self) -> Optional[str]:
        """
        Fetch current scholarship information from API

        Returns:
            Formatted scholarship information or None
        """
        data = self._make_request('scholarships/available')

        if not data:
            return None

        scholarships = "Available Scholarships:\n\n"
        for item in data.get('scholarships', []):
            scholarships += f"💰 {item['name']}\n"
            scholarships += f"   Eligibility: {item['eligibility']}\n"
            scholarships += f"   Amount: ₹{item['amount']:,}\n"
            scholarships += f"   Deadline: {item['deadline']}\n\n"

        return scholarships

    def get_notifications(self, limit: int = 5) -> Optional[str]:
        """
        Fetch latest notifications/announcements from API

        Args:
            limit: Number of notifications to fetch

        Returns:
            Formatted notifications or None
        """
        params = {'limit': limit}
        data = self._make_request('notifications/latest', params)

        if not data:
            return None

        notifications = "Latest Notifications:\n\n"
        for item in data.get('notifications', []):
            notifications += f"📢 {item['title']}\n"
            notifications += f"   {item['message']}\n"
            notifications += f"   Posted: {item['date']}\n\n"

        return notifications

    def check_api_status(self) -> bool:
        """
        Check if API is configured and accessible

        Returns:
            True if API is working, False otherwise
        """
        if not self.api_key or not self.base_url:
            return False

        try:
            data = self._make_request('health')
            return data is not None and data.get('status') == 'ok'
        except:
            return False


# Example usage and testing
if __name__ == "__main__":
    print("=" * 60)
    print("College API Handler - Test Mode")
    print("=" * 60)

    api = CollegeAPIHandler()

    # Check API status
    print("\n1. Checking API Status...")
    if api.check_api_status():
        print("✅ API is configured and accessible")
    else:
        print("⚠️  API not configured or not accessible")
        print("   Please set COLLEGE_API_KEY and COLLEGE_API_BASE_URL in .env file")

    # Test various endpoints
    print("\n2. Testing API Endpoints...")

    print("\n- Fetching admission deadlines...")
    deadlines = api.get_admission_deadlines()
    if deadlines:
        print(deadlines)
    else:
        print("  No data available")

    print("\n- Fetching exam schedule...")
    schedule = api.get_exam_schedule()
    if schedule:
        print(schedule)
    else:
        print("  No data available")

    print("\n- Fetching seat availability...")
    seats = api.get_available_seats()
    if seats:
        print(seats)
    else:
        print("  No data available")

    print("\n" + "=" * 60)
