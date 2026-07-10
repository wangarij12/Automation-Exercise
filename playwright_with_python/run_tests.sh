#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Run all tests
pytest tests/ -v --html=results/report.html --self-contained-html