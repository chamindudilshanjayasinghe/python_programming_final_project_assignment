# team.py

from datetime import datetime
import uuid

class Team:
    """
    Represents a single youth hockey team participating in the cup.
    
    Uses private attributes and properties for encapsulation.
    """
    
    # Class-level variable for the fixed fee (VG suggests placing this in the Cup class,
    # but storing it here for the team's record is also a valid design choice).
    FEE_AMOUNT = 1500.00
    
    def __init__(self, name: str, team_type: str):
        """Initializes a new Team object with auto-generated ID and date."""
        
        # G-Level: Automatically generated ID and creation date
        self.__id = self._generate_id()  # Unique value for each object [cite: 65]
        self.__date = datetime.now().strftime("%Y-%m-%d") # Date when team was created [cite: 66]
        
        # G-Level: Team properties
        self.__name = name.strip() # Name of team [cite: 67]
        self.__type = team_type.lower() # 'girls' or 'boys' [cite: 68]
        self.__fee_paid = False # If paid or not [cite: 69, 75]
        
        # VG-Level: Cancellation handling
        self.__cancellation_date = None # Cancellation date in YYYY-MM-DD format [cite: 94, 95]

    @staticmethod
    def _generate_id():
        """Generates a simple unique ID using part of a UUID."""
        # A persistent ID counter (VG-Advanced) is not strictly required for VG,
        # so we use a UUID approach for uniqueness.
        return uuid.uuid4().int >> 64

    # --- Properties (Encapsulation for G-Level requirements) ---
    
    @property
    def id(self):
        """Unique ID (Read-only as per requirement: not id and date not editable) [cite: 80]"""
        return self.__id

    @property
    def date(self):
        """Creation date (Read-only) [cite: 80]"""
        return self.__date

    @property
    def name(self):
        """Team name (Editable) [cite: 80]"""
        return self.__name

    @name.setter
    def name(self, new_name: str):
        """Setter for team name."""
        if new_name.strip():
            self.__name = new_name.strip()
        else:
            raise ValueError("Team name cannot be empty.")

    @property
    def type(self):
        """Team type ('boys' or 'girls') (Editable as 'gender' [cite: 80])"""
        return self.__type

    @type.setter
    def type(self, new_type: str):
        """Setter for team type."""
        new_type = new_type.lower()
        if new_type in ('boys', 'girls'):
            self.__type = new_type
        else:
            raise ValueError("Team type must be 'boys' or 'girls'.")

    @property
    def fee_paid(self):
        """Fee payment status (Editable) [cite: 80]"""
        return self.__fee_paid

    @fee_paid.setter
    def fee_paid(self, status: bool):
        """Setter for fee payment status."""
        self.__fee_paid = status

    @property
    def cancellation_date(self):
        """Cancellation date (VG Level)"""
        return self.__cancellation_date

    def cancel_team(self):
        """Cancels a team and sets the cancellation date (VG Level) [cite: 94]"""
        if not self.__cancellation_date:
            self.__cancellation_date = datetime.now().strftime("%Y-%MM-%D") # YYYY-MM-DD format [cite: 95]
            return True
        return False # Already cancelled

    # --- Serialization methods for File Handling (VG Level) ---

    def to_dict(self):
        """Returns the team data as a dictionary for saving to file."""
        return {
            'id': self.__id,
            'date': self.__date,
            'name': self.__name,
            'type': self.__type,
            'fee_paid': self.__fee_paid,
            'cancellation_date': self.__cancellation_date
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Creates a Team object from a dictionary loaded from a file."""
        team = cls(data['name'], data['type'])
        team.__id = data['id']
        team.__date = data['date']
        team.__fee_paid = data['fee_paid']
        team.__cancellation_date = data['cancellation_date']
        return team

    # --- Display method ---

    def __str__(self):
        """String representation of the team."""
        paid_status = "YES" if self.fee_paid else "NO"
        cancellation = f", Cancelled: {self.cancellation_date}" if self.cancellation_date else ""
        return (f"ID: {self.id} | Name: {self.name} | Type: {self.type.capitalize()} "
                f"| Created: {self.date} | Fee Paid: {paid_status}"
                f"{cancellation}")