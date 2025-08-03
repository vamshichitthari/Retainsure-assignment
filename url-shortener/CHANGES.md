Implementation Overview
This project implements a simple URL shortening service using Flask with the following features:

POST /api/shorten: Shortens a given valid URL and returns a 6-character alphanumeric short code.

GET /<short_code>: Redirects to the original long URL and increments click count.

GET /api/stats/<short_code>: Returns analytics including original URL, click count, and timestamp of creation.

All data is stored in an in-memory dictionary, suitable for a simplified service (no persistent storage).

Files Modified or Created
app/main.py: Main application logic, Flask routes, and in-memory storage.

tests/test_main.py: Unit tests using pytest for core functionality and edge cases.

requirements.txt: Flask and pytest listed as dependencies.




AI Usage 

Tool Used: ChatGPT (OpenAI GPT-4)

Usage Areas:

Code structuring and function breakdown

Flask route design patterns

Error handling best practices

Unit test scaffolding and coverage planning

Drafting README.md and CHANGES.md documentation

Modifications:

All AI-generated code was reviewed and adjusted to meet assignment requirements

No unreviewed or blindly copied code was used