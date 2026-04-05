# Source Types & Evaluation

Framework for evaluating research sources and determining credibility.

## Source Hierarchy

### Tier 1: Primary Sources (Highest Weight)

Most reliable because they're original:

- **Original research**: Peer-reviewed studies, clinical trials, experimental results
- **Official data**: Government statistics, regulatory filings, official reports
- **Direct documentation**: Patents, standards, specifications, official documentation
- **First-hand accounts**: Interviews, testimony, direct observation, original records

**When to use**: When available and relevant; always prefer primary sources over secondary.

**Red flags**: Be skeptical of primary sources that show unusual methodology or tiny sample sizes.

### Tier 2: Expert Analysis (High Weight)

Credible because expert is evaluating primary sources:

- **Expert commentary**: Domain experts analyzing primary sources with credentials noted
- **Systematic reviews**: Meta-analyses, literature reviews by experts
- **Industry reports**: Gartner, McKinsey, specialized analyst research
- **Technical publications**: IEEE, ACM, domain journals, professional publications
- **Academic textbooks**: University-level treatment by established experts

**When to use**: When primary sources unavailable or when you need synthesis of multiple studies.

**Red flags**: Check the expert's credentials; "analyst at firm X" is stronger than "blogger".

### Tier 3: Quality Secondary (Medium Weight)

Quality journalism and educational content:

- **Quality journalism**: Investigative reporting, major outlet journalists (not tabloids)
- **Educational content**: University courses, textbooks, structured education
- **Professional publications**: Trade journals, industry magazines
- **Company technical blogs**: Engineering blogs from reputable companies
- **Documentation**: Official docs from companies (not always neutral)

**When to use**: For overview, context, and when Tier 1-2 unavailable.

**Red flags**: Does the author cite sources? Are claims attributed? Is it editorial or reporting?

### Tier 4: General Secondary (Lower Weight)

Useful but less reliable:

- **General news**: Breaking news coverage (often incomplete or inaccurate)
- **Encyclopedias**: Wikipedia (good for orientation, follow citations to sources)
- **Aggregators**: News roundups, content summaries
- **User reviews**: Amazon, app store reviews (subjective but useful signal)

**When to use**: For initial orientation, public opinion, crowd sentiment.

**Red flags**: These are summaries; always follow to original sources for facts.

### Tier 5: Informal (Use Cautiously)

Varied quality but valuable for practitioner knowledge:

- **Forums/Social**: Reddit, Twitter, HN, Stack Exchange (peer knowledge, real-world experience)
- **Blogs**: Personal sites (quality varies wildly — evaluate individually)
- **User content**: Comments, discussions, crowdsourced knowledge
- **Podcasts**: Hosted discussions (good for trend/opinion, not facts)

**When to use**: For real-world experience, practitioner knowledge, current sentiment.

**Red flags**: No editorial review; anyone can post; easy to spread misinformation here.

## Evaluation Checklist

For each significant source, systematically check:

| Factor | Questions to Ask |
|--------|------------------|
| **Authority** | Who wrote it? What are their credentials? Institutional backing? Published before? |
| **Currency** | When was it published? Still accurate? Has the field moved on? |
| **Evidence** | Are claims supported by data? Methodology shown? Sources cited? |
| **Purpose** | Is this meant to inform, persuade, sell something? Academic or commercial? |
| **Bias** | Who funded this? Do they have financial interest? Conflicts of interest? |
| **Corroboration** | Do independent sources confirm? Is this consensus or outlier view? |

## Credibility Scoring

Use this framework to assess overall credibility:

```
High confidence:
  - Tier 1-2 sources
  - Multiple independent corroboration
  - No significant conflicts of interest
  - Methodology sound and transparent

Medium confidence:
  - Tier 2-3 sources
  - Some corroboration
  - Minor concerns about bias/methodology
  - Clear limitations noted

Low confidence:
  - Tier 4-5 sources
  - Single source or limited corroboration
  - Significant bias/conflicts noted
  - Or methodology questionable

Flag/Don't use:
  - Contradicted by higher-tier sources
  - Major credibility issues
  - Known misinformation
  - Methodology fundamentally flawed
```

## Domain-Specific Source Guides

Where to look for reliable sources in different fields:

### Technology
- **Tier 1**: arXiv (preprints), ACM, IEEE, GitHub (code is truth)
- **Tier 2**: Company engineering blogs (Google, Microsoft, Meta, etc.)
- **Tier 3**: Tech news (TechCrunch, VentureBeat, but verify claims)
- **Tier 4**: Reddit r/programming, Stack Exchange, HN

### Medical/Health
- **Tier 1**: PubMed, peer-reviewed journals (Lancet, JAMA, Nature Medicine)
- **Tier 1**: Cochrane reviews (systematic reviews of medical evidence)
- **Tier 2**: NIH/CDC official statements
- **Avoid**: WebMD for medical claims (good for education, bad for new research)

### Business/Finance
- **Tier 1**: SEC filings (10-K, 10-Q), earnings calls (actual data)
- **Tier 2**: Analyst reports (Goldman Sachs, McKinsey, Gartner — note fees)
- **Tier 2**: Major financial publications (Bloomberg, WSJ, FT)
- **Avoid**: Twitter hot takes without sources

### Legal
- **Tier 1**: Court documents, official legal databases
- **Tier 2**: Law reviews, legal precedent analysis
- **Tier 3**: Legal news (Above the Law, LawFare, etc.)
- **Avoid**: Non-lawyer interpretation of law

### Science
- **Tier 1**: Nature, Science, domain-specific journals
- **Tier 1**: Preprint servers (arXiv, bioRxiv, medRxiv)
- **Tier 2**: University press releases (about their research)
- **Avoid**: News coverage of science (often oversimplified)

### Market Research
- **Tier 1**: Government statistics (Bureau of Labor, Census, etc.)
- **Tier 1**: Industry trade associations (if not overly promotional)
- **Tier 2**: Analyst firms (Gartner, IDC, Forrester — paid reports)
- **Tier 3**: News coverage, company announcements

## Common Source Traps

### Press Release as Source
The company says X about their product. This is marketing, not news.
- **Fix**: Find the underlying product/study; evaluate independently
- **Ask**: "What evidence supports this beyond the company's claim?"

### Correlation as Causation
"Revenue rose while ad spend rose, therefore ads caused revenue"
- **Fix**: Check if controlling for other variables removes relationship
- **Ask**: "Is there a causal mechanism, or just shared time trend?"

### Sample Size Ignored
Small studies are preliminary, not definitive.
- **Fix**: Check sample size (N), compare to similar studies
- **Ask**: "If N=50, why am I treating this as settled?"

### P-Hacking / Cherry-picking
Published because it found significance; unreported studies found nothing.
- **Fix**: Look for preregistration, multiple studies on same question
- **Ask**: "Is this one positive study among many attempts?"

### Appeal to Authority
"Expert X says Y, therefore Y is true."
- **Fix**: Check if X is actually expert in this domain; what's their evidence?
- **Ask**: "Is this person qualified? What's their evidence?"

### Outdated Consensus
"The consensus in 2010 was X." (Field has moved on to Y)
- **Fix**: Check recent research; consensus evolves
- **Ask**: "When was this published? Has anything more recent challenged it?"

### Citation Fishing
Source cites another source, who cites another, but no one checked the original.
- **Fix**: Follow citations to primary source; read original
- **Ask**: "Am I reading the actual data or a quote of a quote?"

## Credibility Assessment Template

Use this for important sources:

```markdown
## Source: [Title]

**URL**: [Link]
**Date Accessed**: [Date]
**Author**: [Name and credentials]

### Evaluation
- **Tier**: [1-5]
- **Authority**: [Assessment]
- **Currency**: [Assessment]
- **Evidence**: [Assessment]
- **Bias**: [Assessment]
- **Corroboration**: [Does this agree with other sources?]

### Credibility**: [High/Medium/Low]

### Notes**: [Key findings, limitations, usage notes]
```
