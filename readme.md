My App

"My App" is a social media application built with the Django framework, allowing users to register, log in, and post text-based "tweets" with an optional image.

## Features

- User registration and authentication
- Posting tweets with image uploads
- Viewing a feed of all tweets

## Project Setup

### Prerequisites

- Python 3.11+
- pip (Python package installer)

### Installation

1. Clone the repository:
\`\`\`
git clone <repository-url>
cd myproject
\`\`\`

2. Create a virtual environment and activate it:
\`\`\`
python -m venv venv
source venv/bin/activate # On Windows, use `venv\\Scripts\\activate`
\`\`\`

3. Install the required dependencies:
\`\`\`
4. python -m pip install Pillow
pip install Django
\`\`\`

4. Apply database migrations:
\`\`\`
5. python manage.py makemigrations
python manage.py migrate
\`\`\`

5. Create a superuser to access the admin panel (optional):
\`\`\`
python manage.py createsuperuser
\`\`\`

### Running the Server

Start the development server with the following command:

\`\`\`
python manage.py runserver
\`\`\`