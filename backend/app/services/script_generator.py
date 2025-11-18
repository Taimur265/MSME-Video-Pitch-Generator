from typing import Dict, Any, List
from anthropic import Anthropic
from app.core.config import settings


class ScriptGeneratorService:
    """Service for generating video scripts using Claude API."""

    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY) if settings.ANTHROPIC_API_KEY else None

    async def generate_script(
        self,
        content: str,
        language: str = "en",
        style: str = "corporate",
        duration: int = 30,
        industry: str = None
    ) -> Dict[str, Any]:
        """Generate video script and scene breakdowns."""
        if not self.client:
            return self._generate_placeholder_script(content, duration)

        # Calculate number of scenes based on duration
        num_scenes = max(3, duration // 10)

        language_instruction = "Write in English" if language == "en" else "Write in Urdu (use Roman Urdu script)"

        style_instructions = {
            "corporate": "Use a professional, confident tone suitable for investors and financial institutions.",
            "dynamic": "Use an energetic, exciting tone that highlights growth potential and innovation.",
            "storytelling": "Use a narrative approach that tells the business journey and connects emotionally.",
            "minimal": "Use concise, impactful statements with minimal words for maximum effect."
        }

        industry_context = f"This is a {industry} business. " if industry else ""

        prompt = f"""Create a video pitch script for the following business information. {language_instruction}.

{industry_context}Style: {style_instructions.get(style, style_instructions['corporate'])}

Duration: {duration} seconds (approximately {duration * 2.5} words)
Number of scenes: {num_scenes}

Business Information:
{content}

Return a JSON object with this structure:
{{
    "script": "The complete narration script as one flowing text",
    "scenes": [
        {{
            "scene_number": 1,
            "duration_seconds": 5,
            "narration": "Narration text for this scene",
            "visual_prompt": "Detailed description of what should appear visually in this scene for video generation"
        }}
    ],
    "extracted_data": {{
        "business_name": "Extracted business name",
        "key_message": "The main takeaway message",
        "call_to_action": "What viewers should do"
    }}
}}

Guidelines for visual prompts:
- Be specific and descriptive for AI video generation
- Include scene setting, lighting, camera angles
- Describe any text overlays or graphics
- Consider the business type and target audience

Return only the JSON object."""

        response = self.client.messages.create(
            model=settings.CLAUDE_MODEL,
            max_tokens=3000,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            import json
            content = response.content[0].text.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]

            return json.loads(content)
        except (json.JSONDecodeError, IndexError) as e:
            return self._generate_placeholder_script(content, duration)

    def _generate_placeholder_script(self, content: str, duration: int) -> Dict[str, Any]:
        """Generate a placeholder script when API is not available."""
        num_scenes = max(3, duration // 10)
        scene_duration = duration / num_scenes

        scenes = []
        for i in range(num_scenes):
            scenes.append({
                "scene_number": i + 1,
                "duration_seconds": scene_duration,
                "narration": f"Scene {i + 1} narration placeholder",
                "visual_prompt": f"Scene {i + 1} visual placeholder"
            })

        return {
            "script": f"This is a placeholder script for a {duration}-second video. Please configure the Claude API to generate actual content.",
            "scenes": scenes,
            "extracted_data": {
                "business_name": "Your Business",
                "key_message": "Configure API for content",
                "call_to_action": "Contact us for more information"
            }
        }

    async def refine_script(
        self,
        original_script: str,
        feedback: str,
        language: str = "en"
    ) -> str:
        """Refine script based on user feedback."""
        if not self.client:
            return original_script

        prompt = f"""Refine this video pitch script based on the feedback provided.

Original Script:
{original_script}

Feedback:
{feedback}

Language: {"English" if language == "en" else "Urdu (Roman script)"}

Return only the refined script text, no additional explanation."""

        response = self.client.messages.create(
            model=settings.CLAUDE_MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text.strip()

    async def translate_script(self, script: str, target_language: str) -> str:
        """Translate script between English and Urdu."""
        if not self.client:
            return script

        if target_language == "ur":
            instruction = "Translate this script to Urdu. Use Roman Urdu script (Urdu words written in English letters)."
        else:
            instruction = "Translate this Urdu script to English."

        prompt = f"""{instruction}

Script:
{script}

Return only the translated text."""

        response = self.client.messages.create(
            model=settings.CLAUDE_MODEL,
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text.strip()
