# API Integration Setup Guide

This guide explains how to integrate external APIs with the College Helpdesk Chatbot for real-time information retrieval.

## Overview

The chatbot can fetch real-time data from your college management system API, including:
- Admission deadlines
- Exam schedules
- Fee structures
- Scholarship information
- Seat availability
- Latest notifications/announcements

## Quick Start

### 1. Install Required Dependencies

```bash
pip install python-dotenv requests
```

### 2. Configure API Keys

Copy the example environment file and add your API credentials:

```bash
copy .env.example .env
```

Edit the `.env` file with your actual values:

```env
# College Management System API
COLLEGE_API_KEY=your_actual_api_key_here
COLLEGE_API_BASE_URL=https://api.yourcollege.edu.in/v1
```

### 3. Test API Connection

Run the API handler test:

```bash
python src/api_handler.py
```

This will check if your API is configured correctly and test various endpoints.

## How It Works

### Architecture

```
User Query → Chatbot → Intent Detection → API Check → Response
                                           ↓
                                    If API enabled:
                                    Fetch real-time data
                                           ↓
                                    Else: Use static data
```

### Supported Intents with API Integration

| Intent Tag | API Method | Description |
|------------|-----------|-------------|
| `admissions_deadline` | `get_admission_deadlines()` | Fetches current admission deadlines |
| `exam_schedule` | `get_exam_schedule()` | Retrieves exam timetable |
| `admissions_fee` | `get_fee_structure()` | Gets current fee information |
| `admissions_scholarship` | `get_scholarship_info()` | Lists available scholarships |

## API Handler Methods

### Available Methods

```python
from src.api_handler import CollegeAPIHandler

api = CollegeAPIHandler()

# Check API status
api.check_api_status()  # Returns True/False

# Fetch admission deadlines
api.get_admission_deadlines()

# Fetch exam schedule (optional semester filter)
api.get_exam_schedule(semester='odd')

# Fetch fee structure (optional course filter)
api.get_fee_structure(course='CSE')

# Fetch available seats
api.get_available_seats()

# Fetch scholarship information
api.get_scholarship_info()

# Fetch latest notifications (optional limit)
api.get_notifications(limit=5)
```

## API Endpoint Requirements

Your college API should implement the following endpoints:

### 1. Health Check
```
GET /health
Response: {"status": "ok"}
```

### 2. Admission Deadlines
```
GET /admissions/deadlines
Response: {
  "deadlines": [
    {"name": "Application Start", "date": "2024-05-01"},
    {"name": "Application End", "date": "2024-06-30"}
  ]
}
```

### 3. Exam Schedule
```
GET /exams/schedule?semester=odd
Response: {
  "exams": [
    {
      "subject": "Data Structures",
      "date": "2024-12-01",
      "time": "10:00 AM - 1:00 PM"
    }
  ]
}
```

### 4. Fee Structure
```
GET /admissions/fees?course=CSE
Response: {
  "fees": [
    {
      "course": "Computer Science Engineering",
      "amount": 120000,
      "breakdown": {
        "tuition": 100000,
        "lab": 15000,
        "other": 5000
      }
    }
  ]
}
```

### 5. Seat Availability
```
GET /admissions/seats
Response: {
  "courses": [
    {
      "name": "Computer Science Engineering",
      "total_seats": 120,
      "available_seats": 45
    }
  ]
}
```

### 6. Scholarships
```
GET /scholarships/available
Response: {
  "scholarships": [
    {
      "name": "Merit Scholarship",
      "eligibility": "85% and above",
      "amount": 50000,
      "deadline": "2024-07-15"
    }
  ]
}
```

### 7. Notifications
```
GET /notifications/latest?limit=5
Response: {
  "notifications": [
    {
      "title": "Exam Schedule Released",
      "message": "Mid-term exam schedule is now available",
      "date": "2024-11-20"
    }
  ]
}
```

## Authentication

The API handler uses Bearer token authentication:

```
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json
```

## Error Handling

The system gracefully handles API failures:

1. **API Not Configured**: Falls back to static responses from `intents.json`
2. **API Call Fails**: Returns static response with no error message to user
3. **Timeout**: 10-second timeout, then falls back to static responses

## Testing

### Check API Status in Web App

Visit: `http://localhost:5000/health`

Response will include API status:
```json
{
  "status": "ok",
  "model_loaded": true,
  "api": {
    "enabled": true,
    "configured": true,
    "endpoints_available": [
      "admission_deadlines",
      "exam_schedule",
      "fee_structure",
      "scholarship_info",
      "seat_availability",
      "notifications"
    ]
  }
}
```

### Manual Testing

Test the API handler directly:

```bash
python src/api_handler.py
```

## Extending the API

### Adding New Endpoints

1. **Add method to `api_handler.py`**:

```python
def get_course_details(self, course_code: str) -> Optional[str]:
    """Fetch course details from API"""
    params = {'code': course_code}
    data = self._make_request('courses/details', params)

    if not data:
        return None

    # Format and return response
    return formatted_response
```

2. **Map intent to API method in `chatbot.py`**:

```python
api_mappings = {
    'admissions_deadline': api_handler.get_admission_deadlines,
    'exam_schedule': api_handler.get_exam_schedule,
    'course_cse': lambda: api_handler.get_course_details('CSE'),  # New mapping
    # ... other mappings
}
```

3. **Update intents in `intents.json`** if needed

## Security Best Practices

1. **Never commit `.env` file** to version control
2. **Use strong API keys** with proper authentication
3. **Implement rate limiting** on your API endpoints
4. **Use HTTPS only** for API communication
5. **Validate and sanitize** all API responses
6. **Set appropriate timeouts** to prevent hanging requests
7. **Log API errors** but don't expose sensitive information to users

## Troubleshooting

### API Not Working

1. Check `.env` file exists and has correct values
2. Verify API key is valid
3. Test API endpoint directly using curl:
   ```bash
   curl -H "Authorization: Bearer YOUR_KEY" https://api.yourcollege.edu.in/v1/health
   ```
4. Check firewall/network settings
5. Review error logs in console

### Static Responses Only

If you're getting static responses instead of API data:
1. Check `/health` endpoint to see API status
2. Verify `API_ENABLED` is `True` in chatbot
3. Ensure API endpoints return correct JSON format
4. Check API timeout settings (default: 10 seconds)

## Production Deployment

For production use:

1. **Use environment variables** for configuration
2. **Implement caching** for frequently accessed data
3. **Add retry logic** for failed API calls
4. **Monitor API usage** and performance
5. **Set up logging** for debugging
6. **Use API versioning** for backward compatibility
7. **Implement fallback** to cached/static data

## Support

For issues or questions:
- Check the logs in the console
- Test API endpoints manually
- Review API documentation from your college
- Verify network connectivity

## License

This API integration is part of the College Helpdesk Chatbot project.
