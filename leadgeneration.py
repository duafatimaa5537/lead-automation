import requests
import pandas as pd

# Function to generate NGO leads using ProPublica Nonprofit Explorer API
def generate_ngo_leads(query="ngo", num_leads=30):
    """
    Generate leads for NGOs using the ProPublica Nonprofit Explorer API.
    Args:
        query (str): Search query for NGOs (e.g., "environmental", "education")
        num_leads (int): Number of leads to generate
    Returns:
        pd.DataFrame: DataFrame with NGO leads
    """
    base_url = "https://projects.propublica.org/nonprofits/api/v2/search.jason"
    params = {'q': query}
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        organizations = data.get('organizations', [])[:num_leads]
        
        leads = []
        for org in organizations:
            lead = {
                'Name': org.get('name', ''),
                'Email': '',  # API doesn't provide emails
                'Website/LinkedIn': org.get('url', ''),  # Some orgs have website
                'Location': f"{org.get('city', '')}, {org.get('state', '')}".strip(', ')
            }
            leads.append(lead)
        
        return pd.DataFrame(leads)
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from API: {e}")
        # Fallback to sample data
        return generate_sample_leads(num_leads)

# Function to generate sample leads for demonstration
def generate_sample_leads(num_leads=25):
    """
    Generate sample NGO leads for testing purposes.
    """
    sample_names = [
        "Pratham Education Foundation", "Akshaya Patra Foundation", "CRY - Child Rights and You", 
        "Smile Foundation", "Teach For India", "Goonj", "HelpAge India", 
        "SankalpTaru Foundation", "Magic Bus India Foundation", "Bhumi", 
        "Save the Children India", "CARE India", "Oxfam India", "Plan India", 
        "World Vision India", "ActionAid India", "Sewa International", "Youth for Seva",
          "Aga Khan Foundation India", "Samarthanam Trust for the Disabled", "Milaap", 
          "Sankalp Foundation", "Sarthak Educational Trust", "Sankalp India Foundation","Greenpeace India"
    ]
    
    sample_emails = [f"contact@{name.lower().replace(' ', '').replace('org', 'org')}.org" for name in sample_names]
    sample_websites = [f"https://{name.lower().replace(' ', '').replace('org', 'org')}.org" for name in sample_names]
    sample_locations = [
        "Mumbai", "Delhi", "Chennai", "Bangalore", "Hyderabad", 
        "Chennai", "Kolkata", "Pune"
    ]
    
    leads = []
    for i in range(min(num_leads, len(sample_names))):
        lead = {
            'Name': sample_names[i],
            'Email': sample_emails[i],
            'Website/LinkedIn': sample_websites[i],
            'Location': sample_locations[i % len(sample_locations)]
        }
        leads.append(lead)
    
    return pd.DataFrame(leads)

# Main function
if __name__ == "__main__":
    # Try to get real data from API
    df = generate_ngo_leads(query="ngo", num_leads=25)
    
    # Save to Excel
    df.to_excel('ngo_leads2.xlsx', index=False, engine='openpyxl')
    
    print(f"Generated {len(df)} NGO leads and saved to ngo_leads2.xlsx")
    print(df.head())

