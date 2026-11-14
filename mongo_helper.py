
# mongo_helper.py
# Helper class for interacting with MongoDB.

from pymongo import MongoClient
from pymongo.errors import PyMongoError

from config import (
    MONGO_URI,
    MONGO_DB_NAME,
    MONGO_COLLECTION_NAME,
    COL_NAME,
    COL_EMAIL,
    COL_TICKET_STATUS,
    COL_EMAIL_STATUS,
    COL_ATTENDEE_ID,
    COL_ATTENDANCE,
    COL_VERTICAL,
    COL_PANEL_NO,
    COL_SHIFT_NO,
    COL_ENROLLMENT_NO,
    COL_BRANCH,
    COL_LINKEDIN_ID,
    COL_GITHUB_ID,
    COL_VERTICAL_PRIORITY,
)


class MongoDBClient:
    def __init__(self):
        """Initialize the MongoDB connection and collection."""

        if not MONGO_URI:
            raise ValueError("MONGO_URI is not set.")

        if not MONGO_DB_NAME:
            raise ValueError("MONGO_DB_NAME is not set.")

        if not MONGO_COLLECTION_NAME:
            raise ValueError("MONGO_COLLECTION_NAME is not set.")

        self.client = None
        self.db = None
        self.collection = None

        try:
            self.client = MongoClient(
                MONGO_URI,
                serverSelectionTimeoutMS=10000,
            )

            self.client.admin.command("ping")

            self.db = self.client[MONGO_DB_NAME]
            self.collection = self.db[MONGO_COLLECTION_NAME]

            print("[MongoDB] Connection successful.")

        except PyMongoError as exc:
            if self.client is not None:
                self.client.close()

            raise RuntimeError(
                f"Could not connect to MongoDB: {exc}"
            ) from exc

    # --------------------------------------------------------
    # ATTENDEE FIELD DEFINITIONS
    # --------------------------------------------------------

    @staticmethod
    def attendee_fields():
        """Return the supported attendee field names."""

        return [
            COL_NAME,
            COL_EMAIL,
            COL_TICKET_STATUS,
            COL_EMAIL_STATUS,
            COL_ATTENDEE_ID,
            COL_ATTENDANCE,
            COL_VERTICAL,
            COL_PANEL_NO,
            COL_SHIFT_NO,
            COL_ENROLLMENT_NO,
            COL_BRANCH,
            COL_LINKEDIN_ID,
            COL_GITHUB_ID,
            COL_VERTICAL_PRIORITY,
        ]

    # --------------------------------------------------------
    # FIND ATTENDEE BY EMAIL AND NAME
    # --------------------------------------------------------

    def find_attendee_by_email_and_name(
        self,
        email: str,
        name: str,
    ):
        """
        Find an attendee using both email and name.
        """

        query = {
            COL_EMAIL: email.strip(),
            COL_NAME: name.strip(),
        }

        return self.collection.find_one(query)

    # --------------------------------------------------------
    # INSERT FULL ATTENDEE
    # --------------------------------------------------------

    def insert_full_attendee(self, attendee_data: dict):
        """
        Insert a complete attendee record.

        Accepts the new registration fields along with
        ticketing and attendance fields.
        """

        if not isinstance(attendee_data, dict):
            raise TypeError("attendee_data must be a dictionary.")

        if not attendee_data.get(COL_NAME):
            raise ValueError("Attendee Name is required.")

        if not attendee_data.get(COL_EMAIL):
            raise ValueError("College Email ID is required.")

        result = self.collection.insert_one(attendee_data)

        print(
            f"[MongoDB] Inserted attendee: "
            f"{attendee_data.get(COL_NAME)} "
            f"({attendee_data.get(COL_ATTENDEE_ID, 'No ID')})"
        )

        return str(result.inserted_id)

    # --------------------------------------------------------
    # UPDATE ATTENDEE FIELD
    # --------------------------------------------------------

    def update_attendee_field(
        self,
        attendee_id: str,
        field_name: str,
        new_value,
    ):
        """
        Update a field for a specific attendee ID.
        """

        if field_name not in self.attendee_fields():
            raise ValueError(
                f"Unsupported attendee field: {field_name}"
            )

        result = self.collection.update_one(
            {COL_ATTENDEE_ID: attendee_id},
            {"$set": {field_name: new_value}},
        )

        if result.matched_count == 0:
            print(
                f"[MongoDB] WARNING: No attendee found "
                f"with Attendee ID: {attendee_id}"
            )
            return False

        print(
            f"[MongoDB] Updated '{field_name}' "
            f"for {attendee_id} -> {new_value}"
        )

        return True

    # --------------------------------------------------------
    # GET ATTENDEE BY ID
    # --------------------------------------------------------

    def get_attendee(self, attendee_id: str):
        """Retrieve an attendee by Attendee ID."""

        return self.collection.find_one(
            {COL_ATTENDEE_ID: attendee_id}
        )

    # --------------------------------------------------------
    # GET ATTENDEES BY EMAIL
    # --------------------------------------------------------

    def get_attendee_by_email(self, email: str):
        """Retrieve an attendee by college email."""

        return self.collection.find_one(
            {COL_EMAIL: email.strip()}
        )

    # --------------------------------------------------------
    # GET ALL ATTENDEES
    # --------------------------------------------------------

    def get_all_attendees(self):
        """Return all attendee records."""

        return list(self.collection.find({}))

    # --------------------------------------------------------
    # GET ATTENDEES BY QUERY
    # --------------------------------------------------------

    def find_attendees_by_query(self, query: dict):
        """
        Find attendees using a MongoDB query.

        Pass {} to retrieve all attendees.
        """

        if not isinstance(query, dict):
            raise TypeError("query must be a dictionary.")

        return list(self.collection.find(query))

    # --------------------------------------------------------
    # MARK ATTENDANCE
    # --------------------------------------------------------

    def mark_attendance(self, attendee_id: str):
        """
        Atomically mark an attendee as present.

        Returns:
            True  - attendance was updated.
            False - attendee was missing or already attended.
        """

        result = self.collection.update_one(
            {
                COL_ATTENDEE_ID: attendee_id,
                COL_ATTENDANCE: {"$ne": "Attended"},
            },
            {
                "$set": {
                    COL_ATTENDANCE: "Attended",
                }
            },
        )

        if result.modified_count == 1:
            print(
                f"[MongoDB] Attendance marked for {attendee_id}."
            )
            return True

        return False

    # --------------------------------------------------------
    # GET ATTENDANCE STATISTICS
    # --------------------------------------------------------

    def get_attendance_stats(self):
        """Return overall attendance counts."""

        total = self.collection.count_documents({})

        attended = self.collection.count_documents(
            {COL_ATTENDANCE: "Attended"}
        )

        return {
            "total_entries": total,
            "total_attended": attended,
            "total_absent": total - attended,
        }

    # --------------------------------------------------------
    # GET BRANCH-WISE STATISTICS
    # --------------------------------------------------------

    def get_branch_stats(self):
        """Return attendance counts grouped by Branch."""

        pipeline = [
            {
                "$group": {
                    "_id": {
                        "$ifNull": [
                            {
                                "$cond": [
                                    {
                                        "$eq": [
                                            {
                                                "$trim": {
                                                    "input": {
                                                        "$convert": {
                                                            "input": "$Branch",
                                                            "to": "string",
                                                            "onError": "",
                                                            "onNull": "",
                                                        }
                                                    }
                                                }
                                            },
                                            "",
                                        ]
                                    },
                                    "Unknown",
                                    {
                                        "$trim": {
                                            "input": {
                                                "$convert": {
                                                    "input": "$Branch",
                                                    "to": "string",
                                                    "onError": "",
                                                    "onNull": "",
                                                }
                                            }
                                        }
                                    },
                                ]
                            },
                            "Unknown",
                        ]
                    },
                    "total_members": {"$sum": 1},
                    "total_attended": {
                        "$sum": {
                            "$cond": [
                                {
                                    "$eq": [
                                        "$Attendance",
                                        "Attended",
                                    ]
                                },
                                1,
                                0,
                            ]
                        }
                    },
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "branch": "$_id",
                    "total_members": 1,
                    "total_attended": 1,
                    "total_absent": {
                        "$subtract": [
                            "$total_members",
                            "$total_attended",
                        ]
                    },
                }
            },
            {"$sort": {"branch": 1}},
        ]

        return list(self.collection.aggregate(pipeline))

    # --------------------------------------------------------
    # CLOSE CONNECTION
    # --------------------------------------------------------

    def close(self):
        """Close the MongoDB client connection."""

        if self.client is not None:
            self.client.close()
            print("[MongoDB] Connection closed.")
