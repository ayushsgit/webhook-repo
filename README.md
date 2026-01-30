# Setup Guide

This guide will help you set up and run the Webhook project locally on your machine.

## Prerequisites

-   **Python 3.8+**: Ensure Python is installed.
-   **MongoDB**: A running MongoDB instance.

---

## Features & Event Logic

This application listens for specific GitHub events and parses them into a structured format before storing them in MongoDB.

### 1. Push Events
* **Trigger:** Commits pushed to a repository.
* **Data Captured:** Request ID (Commit Hash), Author, Branch references (From/To), and Timestamp.

### 2. Pull Requests
* **Trigger:** When a PR is `opened` or `reopened`.
* **Logic:** Captures the source and target branches to track proposed changes.

### 3. Merge Events (Custom Logic)
* **Trigger:** When a PR is `closed` **AND** the `merged` boolean is `true`.
* **Why this matters:** A `closed` action in GitHub webhooks can mean a PR was rejected (closed without merging) or accepted (merged).
* **Implementation:** The application explicitly checks `payload['pull_request']['merged']` to distinguish actual merges from rejected PRs, logging the action as `MERGE` instead of generic `PULL_REQUEST`.

---

## Step 1: Install Dependencies

1.  **Navigate to the `webhook-repo` directory** in your terminal:
    ```bash
    cd /path/to/webhook-repo
    ```

2.  **Create a virtual environment** (recommended to keep dependencies isolated):
    ```bash
    python3 -m venv .venv
    ```

3.  **Activate the virtual environment**:
    *   On Linux/macOS:
        ```bash
        source .venv/bin/activate
        ```
    *   On Windows:
        ```bash
        .venv\Scripts\activate
        ```

4.  **Install the required packages**:
    ```bash
    pip install -r requirements.txt
    ```

---

## Step 2: Configure MongoDB

The application requires a MongoDB database to store events.

1.  **Install MongoDB**:
    *   **Ubuntu**: `sudo apt install -y mongodb`
    *   **MacOS**: `brew install mongodb-community`
    *   **Windows**: Download installer from MongoDB website.

2.  **Start MongoDB Service**:
    *   **Ubuntu**: `sudo systemctl start mongodb`
    *   **MacOS**: `brew services start mongodb-community`
    *   **General**: Run `mongod` in a separate terminal.

3.  **Verify MongoDB is running**:
    The default URI is `mongodb://localhost:27017/`. If your configuration differs, see Step 3.

---

## Step 3: Environment Configuration

1.  Create a `.env` file in the `webhook-repo` root directory.
2.  Add the following variable if you need to override the default MongoDB URI:

    ```env
    MONGO_URI=mongodb://localhost:27017/
    ```

---

## Step 4: Run the Application

1.  Ensure your virtual environment is activated.
2.  Run the Flask application:
    ```bash
    python run.py
    ```

3.  The output should show:
    ```text
     * Running on http://127.0.0.1:5000
    ```

---

## Step 5: Verify the Application

1.  Open your browser and navigate to `http://127.0.0.1:5000/`.
2.  You should see the application interface or a "Not Found" message depending on your routes.
3.  To test the webhook functionality, you may need to use a tool like `curl` or Postman to send valid JSON data to the webhook endpoint (e.g., `http://127.0.0.1:5000/webhook` or similar, check `app/webhook/routes.py` for exact paths).

## Step 6: Viewing Data in MongoDB (Optional)

To check if data is being stored:
1.  Open a new terminal.
2.  Type `mongosh` or `mongo`.
3.  Run:
    ```javascript
    use techstax_assignment
    db.events.find().pretty()
    ```
