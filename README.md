# 🧪 API Testing Project (Python + Pytest + Requests)

This project is a simple example of **automated API testing** using **Python, pytest, requests, and dotenv**.
The goal is to learn and demonstrate testing API endpoints for CRUD operations (`GET`, `POST`, `PUT`, `DELETE`).

---

## 📂 Project Structure

```
.
├── tests/
│   ├── test_create_new_product.py   # POST testing (create product)
│   ├── test_update_product.py       # PUT + DELETE testing (update & cleanup)
│   ├── test_get_product.py          # GET testing (all products / single product)
├── .env                             # Environment variables (e.g., BASE_URL)
├── requirements.txt                 # Required packages
├── Dockerfile                       # (Optional) for container setup
├── README.md                        # Documentation
```

---

## ⚙️ Setup

1. **Clone the project:**

   ```bash
   git clone https://github.com/GabrielMar27/FakeStoreQaTestApi
   cd FakeStoreQaTestApi
   ```

2. **Create a virtual environment & install dependencies:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate      # Windows

   pip install -r requirements.txt
   ```

3. **Add a `.env` file:**

   ```ini
   BASE_URL=https://fakestoreapi.com
   ```

---

## ▶️ Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_create_new_product.py -v
```

---

## ✅ What the Tests Cover

* **Create product (`POST`)**

  * Validates status code `201`
  * Checks for a generated `id` in the response
  * Includes invalid cases (empty title, negative price, etc.)

* **Read product(s) (`GET`)**

  * All products
  * Single product by `id`

* **Update product (`PUT`)**

  * Creates a test product
  * Updates it and validates changes
  * Cleans up by deleting the product

---

## 🚀 Technologies Used

* [Python 3](https://www.python.org/)
* [pytest](https://docs.pytest.org/)
* [requests](https://docs.python-requests.org/)
* [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## 📌 Notes

* The tests are written for **Fake Store API**: [https://fakestoreapi.com](https://fakestoreapi.com)
* Can be adapted for any API by changing the `BASE_URL` in `.env`.

---

## 🔮 Next Steps

* Add HTML reports (e.g., `pytest-html`)
* Integrate CI/CD (GitHub Actions)
* Add more advanced negative tests
* Integrate **Selenium** for UI testing

# FakeStoreQaTestApi
