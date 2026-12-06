# Contributing to CSV Finance Cleaner

Thank you for your interest in contributing to **CSV Finance Cleaner**!

## How You Can Contribute

1. **Add Bank Export Formats:** Submit sample column headers from different banks or financial platforms to improve automatic column detection.
2. **Expand Categorization Rules:** Suggest new keywords or default categories in `CATEGORY_RULES`.
3. **Bug Reports & Feature Requests:** Open an issue describing the input CSV structure and expected output.

## Submitting Changes

1. Fork the repository and create a new branch (`git checkout -b feature/your-feature`).
2. Add or update unit tests in `test_cleaner.py`.
3. Run the test suite to verify everything passes:
   ```bash
   python -m unittest test_cleaner.py
