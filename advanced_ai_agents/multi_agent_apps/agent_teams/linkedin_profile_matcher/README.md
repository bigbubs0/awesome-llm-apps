# 🔬 LinkedIn Profile Matcher - Biotech & Pharma Recruiter

An AI-powered multi-agent system designed specifically for biotech and pharmaceutical recruiters to match LinkedIn profiles against job descriptions. Optimized for recruiting Medical Directors in Clinical Development and Pharmacovigilance/Drug Safety roles.

## 🎯 Key Features

### Specialized AI Agents

- **Job Description Analyzer Agent**: Extracts and structures requirements from biotech/pharma job descriptions
  - Identifies education, experience, and certification requirements
  - Categorizes must-have vs nice-to-have qualifications
  - Recognizes therapeutic areas and regulatory knowledge needs
  - Understands clinical development and PV/drug safety specific requirements

- **Profile Matcher Agent**: Scores LinkedIn profiles against job requirements
  - Multi-dimensional scoring (0-100 scale):
    - Education Match (0-20 points)
    - Experience Match (0-30 points)
    - Technical Skills Match (0-25 points)
    - Leadership & Soft Skills (0-15 points)
    - Industry Fit (0-10 points)
  - Considers clinical trial phases, regulatory experience, and publications
  - Provides detailed rationale for scores

- **Candidate Ranker Agent**: Ranks candidates and provides recommendations
  - Selects top 5 candidates with detailed analysis
  - Provides key strengths and potential concerns
  - Suggests interview focus areas
  - Recommends personalized outreach strategies
  - Estimates compensation expectations (when inferable)

### Workflow Features

- **Job Description Analysis**: Paste any biotech/pharma job description for automatic requirement extraction
- **Multiple Input Methods**:
  - Manual entry of LinkedIn profile data
  - Bulk CSV upload for processing multiple profiles
- **Detailed Scoring**: Comprehensive scoring across multiple dimensions
- **Top 5 Recommendations**: AI-curated list of best-fit candidates
- **Export Options**: Download results as JSON or formatted reports

## 🚀 How to Run

### 1. Setup Environment

```bash
# Clone the repository (if not already done)
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd advanced_ai_agents/multi_agent_apps/agent_teams/linkedin_profile_matcher

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys

You'll need an OpenAI API key:
- Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

### 3. Run the Application

```bash
streamlit run linkedin_profile_matcher.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 How to Use

### Step 1: Configure API Key
1. Enter your OpenAI API key in the sidebar
2. The tool will validate and activate once the key is entered

### Step 2: Analyze Job Description
1. Navigate to the **"Job Description"** tab
2. Paste the complete job description for your Medical Director or similar role
3. Click **"Analyze Job Description"**
4. Review the extracted requirements (education, experience, skills, etc.)

### Step 3: Add LinkedIn Profiles

**Option A: Manual Entry**
1. Go to the **"LinkedIn Profiles"** tab
2. Select "Manual Entry" as input method
3. Enter the number of profiles you want to evaluate (1-20)
4. For each profile, paste relevant information:
   - Name and LinkedIn URL
   - Current title and company
   - Years of experience and key achievements
   - Education and certifications
   - Relevant skills and experience summary
   - Publications or thought leadership (if applicable)
5. Click **"Save Profiles"**

**Option B: Bulk CSV Upload**
1. Go to the **"LinkedIn Profiles"** tab
2. Select "Bulk Upload (CSV)" as input method
3. Upload a CSV file with columns:
   - Name
   - LinkedIn_URL
   - Current_Title
   - Company
   - Experience_Summary
   - Education
   - Skills
4. The system will automatically load all profiles

### Step 4: Analyze and Rank
1. Click **"Analyze & Rank Candidates"**
2. Wait while the AI agents score each profile (progress bar will show status)
3. The system will analyze all profiles and rank them

### Step 5: Review Top 5 Recommendations
1. Navigate to the **"Top 5 Recommendations"** tab
2. Review detailed analysis for each top candidate:
   - Overall match score (0-100)
   - Match summary
   - Key strengths
   - Potential concerns
   - Interview focus areas
   - Personalized outreach strategy
   - Estimated salary range (if inferable)
3. Export results as JSON or formatted report

## 💼 Use Cases

### Ideal For:
- **Agency Recruiters** specializing in biotech/pharma
- **In-house Recruiters** at pharmaceutical companies
- **Executive Search** for medical directors and clinical leaders
- **Talent Acquisition Teams** building clinical development teams

### Common Roles:
- Medical Directors (Clinical Development)
- Medical Directors (Pharmacovigilance/Drug Safety)
- Clinical Development Leads
- Drug Safety Officers
- Regulatory Affairs Directors
- Medical Affairs Directors

### Therapeutic Areas:
- Oncology
- Immunology
- Rare Diseases
- Cardiovascular
- Neurology
- Infectious Diseases
- And more...

## 🎓 Example Workflow

### Example Job Description:
```
Medical Director, Clinical Development - Oncology

We are seeking an experienced Medical Director to lead our clinical development
programs in solid tumor oncology...

Requirements:
- MD or DO with board certification in Medical Oncology
- 8+ years of clinical development experience in pharma/biotech
- Phase II-III oncology trial experience
- Direct FDA interaction experience
- IND/NDA submission experience
- Strong publication record
```

### Example Profile Input:
```
Name: Dr. Sarah Johnson
LinkedIn: linkedin.com/in/sarahjohnsonmd
Current: Senior Medical Director at Bristol Myers Squibb
Experience: 10 years in oncology clinical development
Education: MD from Johns Hopkins, Board Certified Medical Oncology
Previous: Medical Director at Genentech (5 years), Associate Medical
Director at Pfizer (3 years)
Key Skills: Phase II-III trials, FDA meetings, IND/NDA submissions,
solid tumor experience
Publications: 25+ peer-reviewed articles in top oncology journals
Notable: Led 3 successful FDA approvals in lung cancer and melanoma
```

### System Output:
```
Rank: #1
Score: 92/100
Match Summary: Exceptional fit with extensive oncology clinical development
experience and proven FDA success

Key Strengths:
- 10 years of relevant oncology clinical development experience
- Direct experience with Phase II-III trials in solid tumors
- Multiple successful FDA submissions and approvals
- Strong publication record demonstrating thought leadership
- Leadership progression at top-tier pharma companies

Interview Focus Areas:
- Specific therapeutic area alignment with company pipeline
- Leadership style and team building approach
- Regulatory strategy for complex submissions

Outreach Strategy:
Emphasize the opportunity to lead innovative oncology programs with
novel mechanisms of action. Highlight the company's strong pipeline
and commitment to scientific excellence.
```

## 🔧 Technical Stack

- **Framework**: Streamlit for web interface
- **AI Framework**: Agno (built on Phidata)
- **Model**: OpenAI GPT-4o
- **Data Processing**: Pandas
- **Agent Architecture**: Multi-agent system with specialized roles

## 📊 Scoring Methodology

The system uses a comprehensive 100-point scoring system:

- **Education Match (0-20 points)**
  - Medical degree alignment
  - Board certifications
  - Advanced degrees (PhD, MPH, etc.)

- **Experience Match (0-30 points)**
  - Years of relevant experience
  - Clinical trial phases
  - Therapeutic area match
  - Company tier and reputation

- **Technical Skills Match (0-25 points)**
  - Regulatory knowledge (FDA, EMA, ICH)
  - Clinical trial design and execution
  - Drug safety/PV expertise
  - Data analysis and interpretation

- **Leadership & Soft Skills (0-15 points)**
  - Team management
  - Cross-functional collaboration
  - Communication and presentation skills
  - Strategic thinking

- **Industry Fit (0-10 points)**
  - Career trajectory alignment
  - Publication record
  - Industry network and reputation
  - Cultural fit indicators

## 🎯 Best Practices

### For Best Results:

1. **Job Descriptions**: Provide complete, detailed job descriptions including:
   - Required education and certifications
   - Years of experience needed
   - Specific therapeutic area requirements
   - Regulatory and compliance expectations
   - Leadership responsibilities

2. **Profile Data**: Include as much relevant information as possible:
   - Complete work history with dates
   - Specific achievements and impact
   - Education and certifications
   - Publications and presentations
   - Current compensation (if known)

3. **Multiple Profiles**: Add 5-20 profiles for best ranking results
   - More profiles = better comparative analysis
   - Diverse candidate pool helps identify best fits

4. **Review AI Recommendations**: Use AI insights as a guide, not absolute truth
   - Review match rationale carefully
   - Consider factors AI might miss (geography, visa status, etc.)
   - Use interview focus areas to prepare targeted discussions

## 🔐 Privacy & Ethics

- **Data Privacy**: No profile data is stored permanently
- **Compliance**: Ensure you have rights to use LinkedIn data per their ToS
- **Ethical Use**: Use as a decision-support tool, not for discrimination
- **Human Review**: Always include human judgment in final decisions

## 🚧 Limitations

- **LinkedIn ToS**: This tool requires manual data input - it does NOT scrape LinkedIn
- **API Costs**: Uses OpenAI GPT-4o which has associated costs
- **No Persistence**: Session data is cleared on restart
- **English-focused**: Optimized for English-language profiles
- **US-centric**: Regulatory focus on FDA (though EMA and others are recognized)

## 🛠️ Troubleshooting

### Common Issues:

**"No response from agent"**
- Check your OpenAI API key is valid
- Ensure you have sufficient API credits
- Try with a shorter job description or profile

**"Error analyzing job description"**
- Ensure the job description is in English
- Check for special characters that might cause parsing issues
- Try reformatting the text (remove bullets, use plain text)

**Profiles not loading from CSV**
- Verify CSV has correct column names (case-sensitive)
- Check for encoding issues (use UTF-8)
- Ensure no empty required fields

**Low match scores**
- Profiles may genuinely not match the role
- Try adding more context to profile descriptions
- Ensure job requirements are specific and realistic

## 📈 Future Enhancements

Planned features:
- LinkedIn API integration (when available)
- Browser extension for one-click profile capture
- Database for tracking candidates over time
- Email template generation for outreach
- Calendar integration for interview scheduling
- ATS system integrations
- Multi-language support
- Custom scoring weights

## 📞 Support

For issues or questions:
- Create an issue on the [GitHub repository](https://github.com/Shubhamsaboo/awesome-llm-apps/issues)
- Review the main repository README for general guidance

## 📄 License

This project is part of the awesome-llm-apps repository. See the main repository LICENSE file for details.

## 🙏 Acknowledgments

Built using:
- OpenAI's GPT-4o model
- Phidata/Agno AI framework
- Streamlit for web interface
- The awesome-llm-apps community

---

**Note**: This tool is designed to assist in the recruitment process but should not replace human judgment in hiring decisions. Always conduct thorough interviews and reference checks before making hiring decisions.
