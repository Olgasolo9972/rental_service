# Rental Service

Rental Service is a Django REST API for managing property rentals. The project includes user registration and authentication, property listings, bookings, and reviews. It also supports JWT authentication and can be run in Docker containers.

## Features

- User management (tenants and landlords) with JWT authentication
- CRUD operations for property listings
- Booking system with status management
- Reviews system tied to completed bookings
- Filtering, searching, and ordering for listings and reviews
- Dockerized for easy deployment

## Technology Stack

- Python 3.13
- Django 6.0
- Django REST Framework
- MySQL (can be replaced with other databases via environment variables)
- Docker & Docker Compose
- Faker & Factory Boy (for generating fake data)

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd rental_service
