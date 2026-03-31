import os
from datetime import date
from tavily import TavilyClient

# --- INSTITUTIONAL SIGNAL HUNTER ---
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

def web_scrape_company(industry: str, location: str, company_name: str = None):
    """
    HEURISTIC SIGNAL SOURCING & FINANCIAL DRILLING.
    If company_name is provided, it performs a Tier-1 Financial Audit.
    """
    trusted_domains = [
        "techcrunch.com", "bloomberg.com", "reuters.com", "wsj.com", 
        "sec.gov", "finance.yahoo.com", "investors.com", "reuters.com"
    ]

    try:
        if company_name:
            # 🎯 PRECISION DRILL: Looking for Official S-1, 10-K, or IR Releases
            search_query = f"{company_name} Investor Relations 10-K Revenue EBITDA 2025-2026 actual news"
        else:
            # 🕵️ BROAD SIGNAL: Finding new M&A targets
            search_query = f"Top {industry} companies in {location} estimated ARR revenue run-rate 2025-2026 data leaked"
        
        response = tavily_client.search(
            query=search_query, 
            search_depth="advanced",
            include_domains=trusted_domains if not company_name else None, # Allow IR domains if specific
            max_results=8
        )
        
        context = []
        for result in response.get('results', []):
            context.append(f"Source: {result['url']}\nContent: {result['content'][:1500]}\n")
            
        return "\n--- FINANCIAL SIGNAL ---\n".join(context)
        
    except Exception as e:
        print(f"⚠️ Search Swarm Failure: {e}")
        return "No verifiable signals found."
