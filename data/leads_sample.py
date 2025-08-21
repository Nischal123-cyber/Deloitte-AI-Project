"""
Sample lead data structure and utilities
This module provides the data structure for lead information without generating mock data
"""

LEAD_SCHEMA = {
    'lead_id': 'str',
    'company_name': 'str', 
    'industry': 'str',
    'company_size': 'str',
    'estimated_budget': 'int',
    'engagement_level': 'str',
    'last_engagement': 'datetime',
    'contact_name': 'str',
    'source': 'str',
    'project_type': 'str',
    'score': 'float',
    'qualification': 'str'
}

INDUSTRY_CATEGORIES = [
    'Technology',
    'Healthcare', 
    'Financial Services',
    'Manufacturing',
    'Retail',
    'Energy',
    'Government',
    'Education',
    'Transportation',
    'Telecommunications'
]

COMPANY_SIZE_CATEGORIES = [
    'Enterprise',      # >10,000 employees
    'Mid-market',      # 1,000-10,000 employees  
    'Small'            # <1,000 employees
]

ENGAGEMENT_LEVELS = [
    'High',     # Multiple touchpoints, demo requests, RFP responses
    'Medium',   # Some engagement, content downloads, event attendance
    'Low'       # Initial contact only, limited interaction
]

PROJECT_TYPES = [
    'AI Strategy & Transformation',
    'Agentic AI Implementation', 
    'Sovereign AI Compliance',
    'Physical AI Integration',
    'AI Governance & Ethics',
    'Digital Transformation',
    'Data Analytics & Intelligence',
    'Cloud Migration & Modernization',
    'Process Automation',
    'Cybersecurity & AI'
]

LEAD_SOURCES = [
    'Website',
    'Referral', 
    'Event',
    'Cold Outreach',
    'Social Media',
    'Content Marketing',
    'Partner Network',
    'Industry Conference',
    'Webinar',
    'Search/SEO'
]

def validate_lead_data(lead_dict):
    """Validate lead data against schema"""
    required_fields = ['lead_id', 'company_name', 'industry', 'company_size']
    
    for field in required_fields:
        if field not in lead_dict:
            return False, f"Missing required field: {field}"
    
    # Validate categorical fields
    if lead_dict.get('industry') not in INDUSTRY_CATEGORIES:
        return False, f"Invalid industry: {lead_dict.get('industry')}"
    
    if lead_dict.get('company_size') not in COMPANY_SIZE_CATEGORIES:
        return False, f"Invalid company size: {lead_dict.get('company_size')}"
    
    if lead_dict.get('engagement_level') and lead_dict.get('engagement_level') not in ENGAGEMENT_LEVELS:
        return False, f"Invalid engagement level: {lead_dict.get('engagement_level')}"
    
    return True, "Valid"

def get_scoring_weights():
    """Get default scoring weights for lead qualification"""
    return {
        'industry_weight': 0.30,     # Industry alignment with Deloitte's AI focus
        'company_size_weight': 0.25, # Larger companies = higher scores
        'engagement_weight': 0.25,   # Level of prospect engagement
        'budget_weight': 0.20        # Budget fit for AI projects
    }

def get_qualification_thresholds():
    """Get thresholds for lead qualification categories"""
    return {
        'hot_threshold': 80,    # Hot leads: score >= 80
        'warm_threshold': 60,   # Warm leads: score 60-79
        'cold_threshold': 0     # Cold leads: score < 60
    }

# Industry-specific AI priorities based on Deloitte research
INDUSTRY_AI_PRIORITIES = {
    'Technology': ['Agentic AI', 'Sovereign AI', 'AI Governance'],
    'Healthcare': ['Physical AI', 'AI Ethics', 'Data Privacy'],
    'Financial Services': ['Sovereign AI', 'AI Governance', 'Risk Management'],
    'Manufacturing': ['Physical AI', 'Process Automation', 'Predictive Analytics'],
    'Retail': ['Customer Experience AI', 'Supply Chain AI', 'Personalization'],
    'Energy': ['Physical AI', 'Predictive Maintenance', 'Optimization'],
    'Government': ['Sovereign AI', 'AI Ethics', 'Transparency'],
    'Education': ['AI Ethics', 'Personalized Learning', 'Accessibility'],
    'Transportation': ['Physical AI', 'Autonomous Systems', 'Safety AI'],
    'Telecommunications': ['Network AI', 'Customer Service AI', 'Security']
}

# Budget ranges for different project types (in USD)
PROJECT_BUDGET_RANGES = {
    'AI Strategy & Transformation': (250000, 5000000),
    'Agentic AI Implementation': (500000, 10000000), 
    'Sovereign AI Compliance': (100000, 2000000),
    'Physical AI Integration': (1000000, 15000000),
    'AI Governance & Ethics': (50000, 1000000),
    'Digital Transformation': (200000, 8000000),
    'Data Analytics & Intelligence': (150000, 3000000),
    'Cloud Migration & Modernization': (100000, 5000000),
    'Process Automation': (75000, 2000000),
    'Cybersecurity & AI': (200000, 4000000)
}
