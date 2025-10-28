# cup.py

from ast import Dict
from typing import List, Dict, Union  # noqa: F811
from team import Team
from repository import Repository

class Cup:
    """
    Implements the business logic for the hockey cup, relying on Repository 
    for data management.
    
    VG Level: Handles advanced features like statistics and searching. 
    """
    
    def __init__(self, repository: Repository):
        self.repo = repository
        
    # --- VG Level: Show Statistics [cite: 93] ---
    
    def get_statistics(self) -> Dict[str, Union[int, float]]:
        """Calculates and returns cup statistics."""
        all_teams = self.repo.get_all_teams()
        total_teams = len(all_teams)
        
        # Check if there are any teams to avoid division by zero
        if total_teams == 0:
            return {
                "total_teams": 0,
                "paid_fees_percent": 0.0,
                "cancelled_teams": 0
            }

        paid_fees_count = sum(1 for team in all_teams if team.fee_paid)
        cancelled_count = sum(1 for team in all_teams if team.cancellation_date is not None)
        
        # Calculate percent who paid fees
        paid_fees_percent = (paid_fees_count / total_teams) * 100
        
        return {
            "total_teams": total_teams,
            "paid_fees_percent": round(paid_fees_percent, 2),
            "cancelled_teams": cancelled_count
        }

    # --- VG Level: Search and Filter [cite: 96] ---

    def search_and_filter_teams(self, term: str = None, paid_status: bool = None) -> List[Team]:
        """
        Searches teams by name (if term provided) or filters by payment status.
        Can do both simultaneously. (VG Level) [cite: 96]
        """
        teams = self.repo.get_all_teams()
        results = []
        
        for team in teams:
            # 1. Check Name Search (if term is provided)
            name_match = True
            if term:
                name_match = term.lower() in team.name.lower()
            
            # 2. Check Payment Status Filter (if paid_status is provided)
            payment_match = True
            if paid_status is not None:
                payment_match = team.fee_paid == paid_status
            
            if name_match and payment_match:
                results.append(team)
                
        return results

    # --- G-Level: Listing/Filtering by Type [cite: 79] ---

    def list_teams_by_type(self, team_type: str = 'all') -> List[Team]:
        """Lists all teams, or filters by 'boys' or 'girls' (G-Level) [cite: 79]"""
        all_teams = self.repo.get_all_teams()
        
        if team_type == 'all':
            return all_teams
        
        team_type = team_type.lower()
        if team_type in ('boys', 'girls'):
            return [team for team in all_teams if team.type == team_type]
            
        return [] # Return empty list for invalid type