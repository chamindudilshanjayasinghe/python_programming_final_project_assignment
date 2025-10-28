# repository.py

import json
from typing import List, Dict, Union
from team import Team

class Repository:
    """
    Manages the collection of Team objects and handles data persistence.
    
    VG Level: Handles saving/loading data and Auto-save. [cite: 92, 97]
    """
    
    def __init__(self, filename="cup_data.json"):
        self.filename = filename
        self.__teams: Dict[Union[int, str], Team] = {}
        self.load_data()

    # --- Data Persistence (VG Level) ---
    
    def load_data(self):
        """Loads all team data from a JSON file (VG Level) [cite: 98]"""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                # Reconstruct Team objects from loaded dictionary data
                self.__teams = {team_data['id']: Team.from_dict(team_data) for team_data in data}
            print(f"Data loaded successfully from {self.filename}.")
        except FileNotFoundError:
            print(f"File {self.filename} not found. Starting with an empty repository.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from {self.filename}. Starting with an empty repository.")
            
    def save_data(self):
        """Saves all team data to a JSON file (VG Level) [cite: 98]"""
        try:
            # Convert Team objects back to a list of dictionaries
            data_to_save = [team.to_dict() for team in self.__teams.values()]
            with open(self.filename, 'w') as f:
                json.dump(data_to_save, f, indent=4)
            print(f"Data saved successfully to {self.filename}.")
        except IOError as e:
            print(f"Error saving data to file: {e}")

    def auto_save(self):
        """Triggers a save after each change (VG Level) [cite: 97]"""
        self.save_data()

    # --- Basic Team Management (G/VG Level) ---

    def add_team(self, team: Team):
        """Adds a team to the collection (G-Level) [cite: 91]"""
        if team.id in self.__teams:
            raise ValueError(f"Team with ID {team.id} already exists.")
        self.__teams[team.id] = team
        self.auto_save() # Auto-save [cite: 97]
    
    def get_team_by_id(self, team_id: int) -> Union[Team, None]:
        """Retrieves a specific team by ID (G-Level) [cite: 78]"""
        return self.__teams.get(team_id)

    def remove_team(self, team_id: int) -> bool:
        """Removes a team by ID (G-Level) [cite: 81, 91]"""
        if team_id in self.__teams:
            del self.__teams[team_id]
            self.auto_save() # Auto-save [cite: 97]
            return True
        return False
        
    def get_all_teams(self) -> List[Team]:
        """Returns all teams."""
        return list(self.__teams.values())
        
    def update_team(self, team: Team):
        """Updates a team (G-Level: name, gender, fee-paid status) [cite: 80]"""
        # Since we are modifying the object reference directly, we just need to auto-save.
        # This function serves as a trigger for data persistence.
        self.auto_save() # Auto-save [cite: 97]