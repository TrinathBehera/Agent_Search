from langchain_core.tools import tool
import pandas as pd

df=pd.read_excel("D:\\My_projects\\Internship_Project\\Documents\\AI_Intern_support_tickets.xlsx")
df.dropna()

class Multiple_Tools:
    @tool
    def Search_Tickets(
        ticket_id: str | None = None,
        status: str | None = None,
        category: str | None = None,
        priority: str | None = None,
        agent_id: str | None = None,
        issue_keyword: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        max_response_hrs: float | None = None,
        min_resolution_hrs: float | None = None,
        max_resolution_hrs: float | None = None,
        min_rating: float | None = None,
        max_rating: float | None = None,
        limit: int = 10,
    ) -> str:
        """Search and filter support tickets using any combination of optional criteria."""
        mask = pd.Series(True, index=df.index)

        if ticket_id:
            mask &= df["ticket_id"].fillna("").str.upper() == ticket_id.strip().upper()
        if status:
            mask &= df["status"].fillna("").str.lower() == status.strip().lower()
        if category:
            mask &= df["category"].fillna("").str.lower() == category.strip().lower()
        if priority:
            mask &= df["priority"].fillna("").str.lower() == priority.strip().lower()
        if agent_id:
            mask &= df["agent_id"].fillna("").str.upper() == agent_id.strip().upper()
        if issue_keyword:
            mask &= df["issue_summary"].fillna("").str.lower().str.contains(issue_keyword.strip().lower(), regex=False)
        
        if start_date or end_date:
            created = pd.to_datetime(df["created_at"], errors="coerce")
            if start_date:
                mask &= created >= pd.to_datetime(start_date, errors="coerce")
            if end_date:
                mask &= created <= pd.to_datetime(end_date, errors="coerce")

        if max_response_hrs is not None:
            mask &= pd.to_numeric(df["response_time_hrs"], errors="coerce") <= max_response_hrs
        if min_resolution_hrs is not None:
            mask &= pd.to_numeric(df["resolution_time_hrs"], errors="coerce") >= min_resolution_hrs
        if max_resolution_hrs is not None:
            mask &= pd.to_numeric(df["resolution_time_hrs"], errors="coerce") <= max_resolution_hrs
        if min_rating is not None:
            mask &= pd.to_numeric(df["customer_rating"], errors="coerce") >= min_rating
        if max_rating is not None:
            mask &= pd.to_numeric(df["customer_rating"], errors="coerce") <= max_rating

        result = df[mask].head(limit)
        return result.to_json(orient="records", date_format="iso")
    @tool
    def Find_Unsolved_Tickets(limit: int = 10) -> str:
        """Search support tickets where status is not solved."""
        mask = (df["status"].str.lower() == "open") | (df["status"].str.lower() == "escalated")
        result = df[mask].head(limit)
        return result.to_json(orient="records", date_format="iso")
                    