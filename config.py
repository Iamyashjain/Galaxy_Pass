
# =============================================================================
# Event Ticketing System - Configuration
# =============================================================================

import os
from dotenv import load_dotenv

load_dotenv()


# =============================================================================
# 1. GOOGLE SERVICES CONFIGURATION
# =============================================================================

GOOGLE_SA_JSON = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "")

MAIN_SHEET_LINK = os.getenv("MAIN_SHEET_LINK", "")
MAIN_SHEET_NAME = os.getenv(
    "MAIN_SHEET_NAME",
    "Form_Responses_1",
)

DATA_RANGE_INITIAL = f"{MAIN_SHEET_NAME}!A:Z"

TICKETS_FOLDER_ID = os.getenv("TICKETS_FOLDER_ID", "")
QR_CODES_FOLDER_ID = os.getenv("QR_CODES_FOLDER_ID", "")


# =============================================================================
# 2. EMAIL CONFIGURATION
# =============================================================================

SENDER_EMAIL = os.getenv("SENDER_EMAIL", "")
SENDER_APP_PASSWORD = os.getenv("SENDER_APP_PASSWORD", "")


# =============================================================================
# 3. FILE PATHS AND ASSETS
# =============================================================================

TICKET_TEMPLATE_EMPTY_PATH = os.getenv(
    "TICKET_TEMPLATE_EMPTY_PATH",
    "",
)

EMAIL_MESSAGE_PATH = os.getenv("EMAIL_MESSAGE_PATH", "")
FONT_PATH = os.getenv("FONT_PATH", "")
TESSERACT_CMD_PATH = os.getenv("TESSERACT_CMD_PATH", "")


# =============================================================================
# 4. AUTOMATION CONFIGURATION
# =============================================================================

POLLING_INTERVAL_SECONDS = max(
    1,
    int(os.getenv("POLLING_INTERVAL_SECONDS", "30")),
)


# =============================================================================
# 5. ATTENDEE COLUMN NAMES
# These names must match the Google Sheets headers and MongoDB fields.
# =============================================================================

COL_NAME = os.getenv("COL_NAME", "Name")
COL_EMAIL = os.getenv("COL_EMAIL", "College Email ID")

COL_TICKET_STATUS = os.getenv(
    "COL_TICKET_STATUS",
    "Ticket Status",
)

COL_EMAIL_STATUS = os.getenv(
    "COL_EMAIL_STATUS",
    "Email Status",
)

COL_ATTENDEE_ID = os.getenv(
    "COL_ATTENDEE_ID",
    "Attendee ID",
)

COL_ATTENDANCE = os.getenv(
    "COL_ATTENDANCE",
    "Attendance",
)

# New registration columns

COL_VERTICAL = "Vertical"
COL_PANEL_NO = "Panel No"
COL_SHIFT_NO = "Shift No"

COL_ENROLLMENT_NO = "Enrollment-No / Roll-No"

COL_BRANCH = "Branch"
COL_LINKEDIN_ID = "Linkedin ID"
COL_GITHUB_ID = "Github ID"

COL_VERTICAL_PRIORITY = "Your priority for this vertical"


# =============================================================================
# 6. TICKET IMAGE CONFIGURATION
# =============================================================================

# RGB values used for the attendee name.
R = int(os.getenv("R", "17"))
G = int(os.getenv("G", "17"))
B = int(os.getenv("B", "17"))

TEXT_COLOR = (R, G, B)

DETECTED_FONT_SIZE = os.getenv("FONT_SIZE", "40")

DETECTED_QR_CODE_TARGET_SIZE = os.getenv(
    "QR_CODE_TARGET_SIZE",
    "100",
)

DETECTED_NAME_TEXT_X_POS = os.getenv(
    "NAME_TEXT_X_POS",
    "",
)

DETECTED_NAME_TEXT_Y_POS = os.getenv(
    "NAME_TEXT_Y_POS",
    "0",
)

DETECTED_QR_CODE_X_POS = os.getenv(
    "QR_CODE_X_POS",
    "0",
)

DETECTED_QR_CODE_Y_POS = os.getenv(
    "QR_CODE_Y_POS",
    "0",
)


# =============================================================================
# 7. MONGODB CONFIGURATION
# =============================================================================

MONGO_URI = os.getenv("MONGO_URI", "")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "")
MONGO_COLLECTION_NAME = os.getenv("MONGO_COLLECTION_NAME", "")


# =============================================================================
# 8. COMPLETE ATTENDEE SCHEMA
# =============================================================================

ATTENDEE_FIELDS = [
    COL_VERTICAL,
    COL_PANEL_NO,
    COL_SHIFT_NO,
    COL_EMAIL,
    COL_ENROLLMENT_NO,
    COL_NAME,
    COL_BRANCH,
    COL_LINKEDIN_ID,
    COL_GITHUB_ID,
    COL_VERTICAL_PRIORITY,
    COL_ATTENDEE_ID,
    COL_TICKET_STATUS,
    COL_EMAIL_STATUS,
    COL_ATTENDANCE,
]
