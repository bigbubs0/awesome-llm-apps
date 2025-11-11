from typing import List, Dict, Optional
import json
import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGo


def init_session_state() -> None:
    """Initialize session state variables."""
    defaults = {
        'openai_api_key': "",
        'job_description': "",
        'profiles': [],
        'analysis_results': None,
        'profile_input_method': "Manual Entry"
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def create_job_analyzer_agent() -> Optional[Agent]:
    """Creates an agent specialized in analyzing biotech/pharma job descriptions."""
    if not st.session_state.openai_api_key:
        st.error("Please enter your OpenAI API key first.")
        return None

    return Agent(
        name="Job Description Analyzer",
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        description="Expert in analyzing biotech and pharmaceutical job descriptions, especially for medical directors in clinical development and pharmacovigilance.",
        instructions=[
            "Extract key requirements from job descriptions",
            "Identify must-have vs nice-to-have qualifications",
            "Focus on biotech/pharma specific requirements:",
            "  - Clinical development experience",
            "  - Drug safety/pharmacovigilance expertise",
            "  - Regulatory knowledge (FDA, EMA, ICH guidelines)",
            "  - Therapeutic area experience",
            "  - Leadership and management skills",
            "  - Medical degree and board certification requirements",
            "Categorize requirements into: Education, Experience, Technical Skills, Soft Skills, Certifications",
            "Return structured analysis in JSON format"
        ],
        markdown=True
    )


def create_profile_matcher_agent() -> Optional[Agent]:
    """Creates an agent specialized in matching LinkedIn profiles to job requirements."""
    if not st.session_state.openai_api_key:
        st.error("Please enter your OpenAI API key first.")
        return None

    return Agent(
        name="Profile Matcher",
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        description="Expert in evaluating biotech/pharma professional profiles against job requirements.",
        instructions=[
            "Analyze LinkedIn profiles against extracted job requirements",
            "Score profiles on a 0-100 scale across multiple dimensions:",
            "  - Education Match (0-20 points)",
            "  - Experience Match (0-30 points)",
            "  - Technical Skills Match (0-25 points)",
            "  - Leadership & Soft Skills (0-15 points)",
            "  - Industry Fit (0-10 points)",
            "Consider biotech/pharma specific factors:",
            "  - Clinical trial experience (phases I-IV)",
            "  - Drug safety/PV experience",
            "  - Regulatory interactions",
            "  - Publication record",
            "  - Company reputation and size",
            "Provide detailed rationale for each score",
            "Identify strengths and potential concerns",
            "Return structured analysis in JSON format"
        ],
        markdown=True
    )


def create_ranking_agent() -> Optional[Agent]:
    """Creates an agent specialized in ranking and recommending candidates."""
    if not st.session_state.openai_api_key:
        st.error("Please enter your OpenAI API key first.")
        return None

    return Agent(
        name="Candidate Ranker",
        model=OpenAIChat(
            id="gpt-4o",
            api_key=st.session_state.openai_api_key
        ),
        description="Expert recruiter specializing in biotech/pharma executive placement.",
        instructions=[
            "Rank candidates based on overall scores and qualitative factors",
            "Consider industry-specific factors:",
            "  - Career trajectory in pharma/biotech",
            "  - Cross-functional leadership experience",
            "  - Regulatory and compliance track record",
            "  - Publication and thought leadership",
            "Provide top 5 recommendations with:",
            "  - Overall match score",
            "  - Key strengths",
            "  - Potential concerns",
            "  - Interview focus areas",
            "  - Compensation expectations (if inferable)",
            "Suggest outreach strategy for each candidate",
            "Return structured recommendations in JSON format"
        ],
        markdown=True
    )


def analyze_job_description(job_description: str, analyzer: Agent) -> Dict:
    """Analyze job description and extract key requirements."""
    try:
        response = analyzer.run(
            f"""Analyze this biotech/pharma job description and extract structured requirements:

Job Description:
{job_description}

Return your analysis in this exact JSON format:
{{
    "job_title": "extracted title",
    "key_requirements": {{
        "education": ["requirement1", "requirement2"],
        "experience_years": "X-Y years",
        "must_have_experience": ["requirement1", "requirement2"],
        "nice_to_have_experience": ["requirement1", "requirement2"],
        "technical_skills": ["skill1", "skill2"],
        "soft_skills": ["skill1", "skill2"],
        "certifications": ["cert1", "cert2"],
        "therapeutic_areas": ["area1", "area2"],
        "regulatory_knowledge": ["FDA", "EMA", etc]
    }},
    "role_type": "Clinical Development / Drug Safety / Both",
    "seniority_level": "Director / Senior Director / VP",
    "key_priorities": ["priority1", "priority2", "priority3"]
}}

Only return the JSON object, no markdown formatting."""
        )

        assistant_message = next((msg.content for msg in response.messages if msg.role == 'assistant'), None)
        if not assistant_message:
            raise ValueError("No response from analyzer agent")

        # Clean up markdown formatting if present
        content = assistant_message.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        return json.loads(content)

    except Exception as e:
        st.error(f"Error analyzing job description: {str(e)}")
        return None


def score_profile(profile_data: str, job_requirements: Dict, matcher: Agent) -> Dict:
    """Score a LinkedIn profile against job requirements."""
    try:
        response = matcher.run(
            f"""Score this LinkedIn profile against the job requirements:

Job Requirements:
{json.dumps(job_requirements, indent=2)}

LinkedIn Profile:
{profile_data}

Return your analysis in this exact JSON format:
{{
    "candidate_name": "extracted name",
    "profile_url": "URL if provided",
    "scores": {{
        "education_match": 0-20,
        "experience_match": 0-30,
        "technical_skills_match": 0-25,
        "leadership_match": 0-15,
        "industry_fit": 0-10
    }},
    "total_score": 0-100,
    "strengths": ["strength1", "strength2", "strength3"],
    "concerns": ["concern1", "concern2"],
    "key_highlights": ["highlight1", "highlight2", "highlight3"],
    "current_title": "extracted title",
    "current_company": "extracted company",
    "years_of_experience": X,
    "relevant_experience": "brief summary",
    "match_rationale": "detailed explanation of scoring"
}}

Only return the JSON object, no markdown formatting."""
        )

        assistant_message = next((msg.content for msg in response.messages if msg.role == 'assistant'), None)
        if not assistant_message:
            raise ValueError("No response from matcher agent")

        # Clean up markdown formatting if present
        content = assistant_message.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        return json.loads(content)

    except Exception as e:
        st.error(f"Error scoring profile: {str(e)}")
        return None


def rank_candidates(scored_profiles: List[Dict], job_requirements: Dict, ranker: Agent) -> Dict:
    """Rank candidates and provide top 5 recommendations."""
    try:
        response = ranker.run(
            f"""Rank these candidates and provide top 5 recommendations:

Job Requirements:
{json.dumps(job_requirements, indent=2)}

Scored Candidates:
{json.dumps(scored_profiles, indent=2)}

Return your recommendations in this exact JSON format:
{{
    "top_5_candidates": [
        {{
            "rank": 1,
            "candidate_name": "name",
            "total_score": 0-100,
            "match_summary": "brief summary",
            "key_strengths": ["strength1", "strength2", "strength3"],
            "potential_concerns": ["concern1", "concern2"],
            "interview_focus_areas": ["area1", "area2", "area3"],
            "outreach_strategy": "personalized approach recommendation",
            "estimated_salary_range": "if inferable from profile"
        }}
    ],
    "overall_talent_pool_assessment": "brief assessment of candidate quality",
    "recommendations_for_search": "suggestions if pool quality is low"
}}

Only return the JSON object, no markdown formatting."""
        )

        assistant_message = next((msg.content for msg in response.messages if msg.role == 'assistant'), None)
        if not assistant_message:
            raise ValueError("No response from ranker agent")

        # Clean up markdown formatting if present
        content = assistant_message.strip()
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()

        return json.loads(content)

    except Exception as e:
        st.error(f"Error ranking candidates: {str(e)}")
        return None


def display_candidate_card(candidate: Dict, rank: int) -> None:
    """Display a candidate recommendation card."""
    with st.container():
        col1, col2 = st.columns([1, 4])

        with col1:
            st.markdown(f"### #{rank}")
            st.metric("Score", f"{candidate['total_score']}/100")

        with col2:
            st.markdown(f"### {candidate['candidate_name']}")
            st.markdown(f"**{candidate.get('match_summary', '')}**")

            with st.expander("📊 Detailed Analysis", expanded=False):
                st.markdown("**Key Strengths:**")
                for strength in candidate.get('key_strengths', []):
                    st.markdown(f"- ✅ {strength}")

                if candidate.get('potential_concerns'):
                    st.markdown("**Potential Concerns:**")
                    for concern in candidate.get('potential_concerns', []):
                        st.markdown(f"- ⚠️ {concern}")

                st.markdown("**Interview Focus Areas:**")
                for area in candidate.get('interview_focus_areas', []):
                    st.markdown(f"- 🎯 {area}")

                st.markdown("**Outreach Strategy:**")
                st.info(candidate.get('outreach_strategy', 'Not provided'))

                if candidate.get('estimated_salary_range'):
                    st.markdown(f"**Estimated Salary Range:** {candidate['estimated_salary_range']}")

        st.divider()


def main() -> None:
    st.set_page_config(
        page_title="LinkedIn Profile Matcher - Biotech/Pharma Recruiter",
        page_icon="🔬",
        layout="wide"
    )

    st.title("🔬 LinkedIn Profile Matcher")
    st.subheader("Biotech & Pharma Executive Recruiting Assistant")
    st.caption("Specialized for Medical Directors in Clinical Development and Pharmacovigilance")

    init_session_state()

    # Sidebar Configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            value=st.session_state.openai_api_key,
            help="Get your API key from platform.openai.com"
        )
        if api_key:
            st.session_state.openai_api_key = api_key
            st.success("✅ API Key set")

        st.divider()

        st.markdown("### 📋 About This Tool")
        st.markdown("""
        This AI-powered tool helps you:
        - Analyze job descriptions
        - Match LinkedIn profiles
        - Rank top 5 candidates
        - Get outreach recommendations

        **Optimized for:**
        - Medical Directors
        - Clinical Development
        - Pharmacovigilance/Drug Safety
        - Biotech & Pharma sectors
        """)

        if st.button("🔄 Reset Session"):
            for key in list(st.session_state.keys()):
                if key != 'openai_api_key':
                    del st.session_state[key]
            st.rerun()

    if not st.session_state.openai_api_key:
        st.warning("⚠️ Please enter your OpenAI API key in the sidebar to continue.")
        st.info("👈 Enter your API key in the sidebar to get started")
        return

    # Main Interface
    tab1, tab2, tab3 = st.tabs(["📝 Job Description", "👥 LinkedIn Profiles", "🏆 Top 5 Recommendations"])

    with tab1:
        st.markdown("### Paste the Job Description")
        st.caption("Paste the complete job description for the Medical Director or similar role")

        job_desc = st.text_area(
            "Job Description",
            value=st.session_state.job_description,
            height=300,
            placeholder="""Example:
Medical Director, Clinical Development

We are seeking an experienced Medical Director to lead our clinical development programs in oncology...

Requirements:
- MD or DO with board certification
- 8+ years clinical development experience
- Phase II-III trial experience
- FDA submission experience
- etc."""
        )

        if job_desc != st.session_state.job_description:
            st.session_state.job_description = job_desc
            st.session_state.analysis_results = None

        if st.button("🔍 Analyze Job Description", type="primary"):
            if not job_desc:
                st.error("Please enter a job description first")
            else:
                with st.spinner("Analyzing job description..."):
                    analyzer = create_job_analyzer_agent()
                    if analyzer:
                        job_analysis = analyze_job_description(job_desc, analyzer)
                        if job_analysis:
                            st.session_state.job_analysis = job_analysis
                            st.success("✅ Job description analyzed!")
                            st.json(job_analysis)

        if st.session_state.get('job_analysis'):
            st.markdown("### 📊 Extracted Requirements")
            analysis = st.session_state.job_analysis

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Job Title", analysis.get('job_title', 'N/A'))
            with col2:
                st.metric("Role Type", analysis.get('role_type', 'N/A'))
            with col3:
                st.metric("Seniority", analysis.get('seniority_level', 'N/A'))

            with st.expander("View Detailed Requirements", expanded=False):
                st.json(analysis.get('key_requirements', {}))

    with tab2:
        st.markdown("### Add LinkedIn Profiles to Evaluate")

        input_method = st.radio(
            "Choose input method:",
            ["Manual Entry", "Bulk Upload (CSV)"],
            horizontal=True
        )

        if input_method == "Manual Entry":
            st.markdown("#### Enter LinkedIn Profile Information")
            st.caption("You can paste profile data, URLs, or manually enter key information")

            num_profiles = st.number_input(
                "Number of profiles to add",
                min_value=1,
                max_value=20,
                value=5
            )

            profiles_data = []
            for i in range(int(num_profiles)):
                with st.expander(f"Profile #{i+1}", expanded=(i < 3)):
                    profile_text = st.text_area(
                        f"Profile {i+1} Data",
                        height=150,
                        placeholder=f"""Example:
Name: Dr. Jane Smith
LinkedIn: linkedin.com/in/janesmith
Current: Medical Director at Pfizer
Experience: 10 years in clinical development, oncology focus
Education: MD from Harvard, Board Certified Internal Medicine
Previous: Clinical Lead at Novartis, Associate Medical Director at Merck
Key Skills: Phase II-III trials, FDA interactions, IND submissions
Publications: 15+ peer-reviewed articles
""",
                        key=f"profile_{i}"
                    )
                    if profile_text:
                        profiles_data.append(profile_text)

            if st.button("💾 Save Profiles", type="primary"):
                st.session_state.profiles = profiles_data
                st.success(f"✅ Saved {len(profiles_data)} profiles")

        else:  # Bulk Upload
            st.markdown("#### Upload CSV File")
            st.caption("CSV should have columns: Name, LinkedIn_URL, Current_Title, Company, Experience_Summary, Education, Skills")

            uploaded_file = st.file_uploader("Choose CSV file", type=['csv'])
            if uploaded_file:
                import pandas as pd
                df = pd.read_csv(uploaded_file)
                st.dataframe(df)

                profiles_data = []
                for _, row in df.iterrows():
                    profile_text = f"""
Name: {row.get('Name', 'N/A')}
LinkedIn: {row.get('LinkedIn_URL', 'N/A')}
Current: {row.get('Current_Title', 'N/A')} at {row.get('Company', 'N/A')}
Experience: {row.get('Experience_Summary', 'N/A')}
Education: {row.get('Education', 'N/A')}
Skills: {row.get('Skills', 'N/A')}
"""
                    profiles_data.append(profile_text)

                st.session_state.profiles = profiles_data
                st.success(f"✅ Loaded {len(profiles_data)} profiles from CSV")

        if st.session_state.profiles:
            st.markdown(f"### 📊 {len(st.session_state.profiles)} Profiles Ready")

            if st.session_state.get('job_analysis'):
                if st.button("🚀 Analyze & Rank Candidates", type="primary"):
                    if not st.session_state.profiles:
                        st.error("Please add profiles first")
                    else:
                        progress_bar = st.progress(0)
                        status_text = st.empty()

                        matcher = create_profile_matcher_agent()
                        ranker = create_ranking_agent()

                        if matcher and ranker:
                            # Score all profiles
                            scored_profiles = []
                            total_profiles = len(st.session_state.profiles)

                            for idx, profile in enumerate(st.session_state.profiles):
                                status_text.text(f"Scoring profile {idx+1}/{total_profiles}...")
                                score = score_profile(
                                    profile,
                                    st.session_state.job_analysis,
                                    matcher
                                )
                                if score:
                                    scored_profiles.append(score)
                                progress_bar.progress((idx + 1) / total_profiles)

                            # Rank candidates
                            status_text.text("Ranking candidates...")
                            rankings = rank_candidates(
                                scored_profiles,
                                st.session_state.job_analysis,
                                ranker
                            )

                            if rankings:
                                st.session_state.rankings = rankings
                                progress_bar.progress(1.0)
                                status_text.text("✅ Analysis complete!")
                                st.success("Analysis complete! View results in the 'Top 5 Recommendations' tab")
            else:
                st.info("👈 Please analyze the job description first (in the Job Description tab)")

    with tab3:
        if st.session_state.get('rankings'):
            rankings = st.session_state.rankings

            st.markdown("## 🏆 Top 5 Candidate Recommendations")

            # Overall assessment
            if rankings.get('overall_talent_pool_assessment'):
                st.info(f"**Talent Pool Assessment:** {rankings['overall_talent_pool_assessment']}")

            st.divider()

            # Display top 5
            for idx, candidate in enumerate(rankings.get('top_5_candidates', [])[:5], 1):
                display_candidate_card(candidate, idx)

            # Additional recommendations
            if rankings.get('recommendations_for_search'):
                st.markdown("### 💡 Additional Search Recommendations")
                st.warning(rankings['recommendations_for_search'])

            # Export options
            st.markdown("### 📥 Export Results")
            col1, col2 = st.columns(2)

            with col1:
                if st.button("📄 Export as JSON"):
                    json_str = json.dumps(rankings, indent=2)
                    st.download_button(
                        "Download JSON",
                        json_str,
                        "candidate_rankings.json",
                        "application/json"
                    )

            with col2:
                if st.button("📊 Export as Report"):
                    report = f"""
# Candidate Ranking Report

## Job: {st.session_state.job_analysis.get('job_title', 'N/A')}

## Top 5 Candidates

"""
                    for idx, candidate in enumerate(rankings.get('top_5_candidates', [])[:5], 1):
                        report += f"""
### {idx}. {candidate['candidate_name']} - Score: {candidate['total_score']}/100

**Summary:** {candidate['match_summary']}

**Key Strengths:**
{chr(10).join(f"- {s}" for s in candidate.get('key_strengths', []))}

**Outreach Strategy:** {candidate.get('outreach_strategy', 'N/A')}

---
"""

                    st.download_button(
                        "Download Report",
                        report,
                        "candidate_report.md",
                        "text/markdown"
                    )

        else:
            st.info("👈 Complete the analysis in the 'LinkedIn Profiles' tab to see recommendations here")
            st.markdown("""
            ### How to use this tool:

            1. **Job Description Tab:** Paste and analyze your job description
            2. **LinkedIn Profiles Tab:** Add candidate profiles and run analysis
            3. **Top 5 Recommendations Tab:** View ranked candidates with detailed insights

            The AI will analyze profiles across multiple dimensions and provide:
            - Match scores (0-100)
            - Strengths and concerns
            - Interview focus areas
            - Personalized outreach strategies
            """)


if __name__ == "__main__":
    main()
