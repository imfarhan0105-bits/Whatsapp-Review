# WhatsApp-Review – Backend

## Overview
This backend handles WhatsApp messages forwarded by Twilio (as suggested), manages a multi-step message flow (as needed), stores reviews in PostgreSQL, and exposes an API for the frontend dashboard. It is fully built using Python, FastAPI and SQLAlchemy.

## Features
- WhatsApp webhook integration using Twilio
- Multi-step automated conversation flow:
  1. Ask for user name
  2. Ask for product name
  3. Ask for review
- Stores collected data in PostgreSQL
- Exposes REST API to retrieve saved reviews

## Requirements
- Python 3.10+
- PostgreSQL
- Virtual environment is recommended 