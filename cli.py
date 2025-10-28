# cli.py

from team import Team
from cup import Cup

class CLI:
    """
    Handles the Command Line Interface (CLI) and user interaction.
    """
    
    def __init__(self, cup: Cup):
        self.cup = cup
        self.repo = cup.repo # Access to repository for direct team manipulation

    def run(self):
        """The main loop for the menu-driven interface (G-Level) [cite: 61]"""
        while True:
            self._display_menu()
            choice = input("Enter your choice (0-9): ").strip()
            
            if choice == '0':
                self._exit_program() # Cleanly exit [cite: 82]
                break
            
            # --- G-Level Features ---
            elif choice == '1':
                self._add_new_team() # Create [cite: 64]
            elif choice == '2':
                self._view_team_by_id() # Read [cite: 78]
            elif choice == '3':
                self._list_teams('all') # List All [cite: 79]
            elif choice == '4':
                self._list_teams_by_type_menu() # List by Type [cite: 79]
            elif choice == '5':
                self._update_team_details() # Update [cite: 80]
            elif choice == '6':
                self._delete_team() # Delete [cite: 81]
                
            # --- VG-Level Features ---
            elif choice == '7':
                self._show_statistics() # Show Statistics [cite: 93]
            elif choice == '8':
                self._search_filter_teams_menu() # Search and Filter [cite: 96]
            elif choice == '9':
                self._cancel_team() # Cancellation Handling [cite: 94]
            
            else:
                print("Invalid choice. Please try again.")
            
            print("-" * 50)
    
    def _display_menu(self):
        """Displays the main menu."""
        print("\n🏆 Youth Hockey Cup Management System 🏆")
        print("--- G-Level Functions ---")
        print("1. Add new team")
        print("2. View team by ID")
        print("3. List ALL teams")
        print("4. List teams by type (Boys/Girls)")
        print("5. Update team details (Name/Type/Fee Paid)")
        print("6. Delete team by ID")
        print("--- VG-Level Functions ---")
        print("7. Show Cup Statistics")
        print("8. Search/Filter Teams (by Name or Payment Status)")
        print("9. Cancel Team Registration")
        print("0. Exit program")

    # --- Core Team Management Implementations (G-Level) ---
    
    def _get_valid_id(self, prompt="Enter Team ID: ") -> int:
        """Helper for robust ID input (Advanced functionality: Error handling [cite: 104])"""
        while True:
            try:
                team_id = int(input(prompt))
                return team_id
            except ValueError:
                print("Invalid ID. Please enter a whole number.")

    def _add_new_team(self):
        """Implements team creation (G-Level) [cite: 64]"""
        name = input("Enter team name: ").strip()
        while not name:
            print("Name cannot be empty.")
            name = input("Enter team name: ").strip()

        team_type = input("Enter team type (Boys/Girls): ").lower().strip()
        while team_type not in ('boys', 'girls'):
            print("Invalid type. Must be 'boys' or 'girls'.")
            team_type = input("Enter team type (Boys/Girls): ").lower().strip()
            
        try:
            new_team = Team(name, team_type)
            self.repo.add_team(new_team)
            print(f"✅ Team '{new_team.name}' created successfully with ID: {new_team.id}")
            print(f"Participation Fee: ${new_team.FEE_AMOUNT} (Note: This is the fee amount, not the 'fee paid' status) [cite: 76]")
        except Exception as e:
            print(f"❌ An error occurred while adding the team: {e}")

    def _view_team_by_id(self):
        """Implements viewing a specific team (G-Level) [cite: 78]"""
        team_id = self._get_valid_id()
        team = self.repo.get_team_by_id(team_id)
        
        if team:
            print("--- Team Details ---")
            print(team)
        else:
            print(f"❌ Team with ID {team_id} not found.")

    def _list_teams(self, team_type: str):
        """Helper to display a list of teams."""
        teams_list = self.cup.list_teams_by_type(team_type)
        if not teams_list:
            print(f"No {team_type.capitalize()} teams registered.")
            return

        print(f"--- Listing {team_type.capitalize()} Teams ---")
        for team in teams_list:
            print(team)

    def _list_teams_by_type_menu(self):
        """Menu for listing teams (G-Level) [cite: 79]"""
        print("\n--- List Teams by Type ---")
        print("1. List Boys Teams")
        print("2. List Girls Teams")
        
        choice = input("Enter choice (1/2): ").strip()
        if choice == '1':
            self._list_teams('boys')
        elif choice == '2':
            self._list_teams('girls')
        else:
            print("Invalid choice.")

    def _update_team_details(self):
        """Implements team update (G-Level) [cite: 80]"""
        team_id = self._get_valid_id()
        team = self.repo.get_team_by_id(team_id)

        if not team:
            print(f"❌ Team with ID {team_id} not found.")
            return

        print(f"Updating Team: {team.name} (ID: {team.id})")
        print("Properties to Update:")
        print("1. Name")
        print("2. Type (Boys/Girls)")
        print("3. Fee Paid Status")
        
        prop_choice = input("Enter property number to update: ").strip()

        try:
            if prop_choice == '1':
                new_name = input(f"Enter new name (Current: {team.name}): ").strip()
                if new_name:
                    team.name = new_name
                    print("✅ Name updated.")
            elif prop_choice == '2':
                new_type = input(f"Enter new type (Current: {team.type.capitalize()}): ").strip()
                team.type = new_type
                print("✅ Type updated.")
            elif prop_choice == '3':
                new_status = input(f"Set Fee Paid (Y/N) (Current: {'Y' if team.fee_paid else 'N'}): ").lower().strip()
                if new_status == 'y':
                    team.fee_paid = True
                elif new_status == 'n':
                    team.fee_paid = False
                else:
                    raise ValueError("Invalid input for fee status.")
                print("✅ Fee Paid status updated.")
            else:
                print("Invalid property choice.")
                return

            self.repo.update_team(team) # Triggers Auto-Save (VG Level) [cite: 97]

        except ValueError as e:
            print(f"❌ Update failed: {e}")

    def _delete_team(self):
        """Implements team deletion (G-Level) [cite: 81]"""
        team_id = self._get_valid_id()
        
        if self.repo.remove_team(team_id):
            print(f"✅ Team with ID {team_id} successfully deleted.")
        else:
            print(f"❌ Team with ID {team_id} not found.")

    # --- VG-Level Implementations ---

    def _show_statistics(self):
        """Implements showing statistics (VG-Level) [cite: 93]"""
        stats = self.cup.get_statistics()
        
        print("\n📊 Cup Statistics 📊")
        print(f"Total Teams Registered: {stats['total_teams']}")
        print(f"Teams Who Paid Fees: {stats['paid_fees_percent']}%")
        print(f"Teams with Cancelled Registration: {stats['cancelled_teams']}")

    def _search_filter_teams_menu(self):
        """Implements search and filter menu (VG-Level) [cite: 96]"""
        print("\n🔍 Search and Filter Teams 🔍")
        search_term = input("Search by Name (or leave blank): ").strip() or None
        
        paid_input = input("Filter by Paid Status (Y/N/Any): ").lower().strip()
        paid_status = None
        if paid_input == 'y':
            paid_status = True
        elif paid_input == 'n':
            paid_status = False
        
        results = self.cup.search_and_filter_teams(search_term, paid_status)
        
        if not results:
            print("No teams match the search/filter criteria.")
            return

        print("\n--- Search Results ---")
        for team in results:
            print(team)

    def _cancel_team(self):
        """Implements cancellation handling (VG-Level) [cite: 94]"""
        team_id = self._get_valid_id("Enter ID of team to cancel: ")
        team = self.repo.get_team_by_id(team_id)
        
        if not team:
            print(f"❌ Team with ID {team_id} not found.")
            return
            
        if team.cancel_team():
            self.repo.update_team(team) # Auto-save the cancellation date [cite: 97]
            print(f"✅ Team '{team.name}' (ID: {team.id}) has been cancelled as of {team.cancellation_date}.")
        else:
            print(f"❌ Team '{team.name}' is already cancelled on {team.cancellation_date}.")

    def _exit_program(self):
        """Exits the program cleanly (G-Level) [cite: 82]"""
        self.repo.save_data() # Final save ensures all data is persisted
        print("Goodbye! All data saved.")