import io
from typing import Dict, Any
import pdfplumber
from anthropic import Anthropic
from app.core.config import settings


class PDFExtractorService:
    """Service for extracting and processing content from PDF documents."""

    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY) if settings.ANTHROPIC_API_KEY else None

    async def extract_content(self, pdf_content: bytes) -> Dict[str, Any]:
        """Extract text and structure from PDF."""
        # Extract raw text from PDF
        text = self._extract_text(pdf_content)

        # If Claude API is available, use it to structure the content
        if self.client:
            structured_data = await self._structure_with_claude(text)
        else:
            structured_data = self._basic_structure(text)

        return structured_data

    def _extract_text(self, pdf_content: bytes) -> str:
        """Extract raw text from PDF using pdfplumber."""
        text_parts = []

        with pdfplumber.open(io.BytesIO(pdf_content)) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    text_parts.append(text)

        return "\n\n".join(text_parts)

    async def _structure_with_claude(self, text: str) -> Dict[str, Any]:
        """Use Claude to structure the extracted content."""
        prompt = f"""Analyze this business feasibility report or proposal and extract key information for creating a video pitch.

Extract the following in JSON format:
{{
    "business_name": "Name of the business",
    "business_type": "Type of business (manufacturing/agriculture/services/retail)",
    "product_or_service": "Main product or service description",
    "target_market": "Target market description",
    "problem_solved": "What problem does this business solve",
    "unique_value_proposition": "What makes this business unique",
    "market_opportunity": "Market size and opportunity",
    "financial_highlights": {{
        "investment_required": "Amount needed",
        "revenue_projection": "Expected revenue",
        "break_even": "Time to break even",
        "roi": "Expected ROI"
    }},
    "team_background": "Key team members and their experience",
    "milestones": ["Key achievements or milestones"],
    "call_to_action": "What action should viewers take"
}}

Document content:
{text[:15000]}

Return only the JSON object, no additional text."""

        response = self.client.messages.create(
            model=settings.CLAUDE_MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            import json
            content = response.content[0].text
            # Clean up the response
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]

            return json.loads(content)
        except (json.JSONDecodeError, IndexError):
            return self._basic_structure(text)

    def _basic_structure(self, text: str) -> Dict[str, Any]:
        """Basic text structure without AI processing."""
        return {
            "raw_text": text[:10000],
            "business_name": "",
            "business_type": "",
            "product_or_service": "",
            "target_market": "",
            "problem_solved": "",
            "unique_value_proposition": "",
            "market_opportunity": "",
            "financial_highlights": {},
            "team_background": "",
            "milestones": [],
            "call_to_action": ""
        }
