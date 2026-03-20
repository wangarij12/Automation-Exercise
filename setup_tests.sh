#!/bin/bash

#setup python virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

#install dependencies
source venv/bin/activate

echo \n"Virtual environment activated.\n"

echo "Installing dependencies..."

pip install -r requirements.txt

#install playwright browsers
playwright install

echo \n"Setup complete. You can now run your tests using 'pytest'.\n"