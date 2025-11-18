"""Seed default video templates for different industries."""
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.models.video import VideoTemplate, VideoStyle


DEFAULT_TEMPLATES = [
    # Manufacturing Templates
    {
        "name": "Manufacturing Showcase",
        "description": "Highlight your manufacturing capabilities, production facilities, and product quality",
        "industry": "manufacturing",
        "style": VideoStyle.CORPORATE,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Modern manufacturing facility exterior, clean industrial design, professional lighting",
                "narration_focus": "Introduction and company overview"
            },
            {
                "scene": 2,
                "prompt": "Production line in action, workers in safety gear, quality control process",
                "narration_focus": "Production capabilities and quality"
            },
            {
                "scene": 3,
                "prompt": "Finished products display, packaging, satisfied customers",
                "narration_focus": "Products and market reach"
            },
            {
                "scene": 4,
                "prompt": "Team meeting, growth charts, future expansion plans",
                "narration_focus": "Growth potential and call to action"
            }
        ],
        "default_duration": 30
    },
    {
        "name": "Factory Innovation",
        "description": "Showcase technological innovation and modern manufacturing processes",
        "industry": "manufacturing",
        "style": VideoStyle.DYNAMIC,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Dramatic reveal of automated machinery, robotic arms, cutting-edge technology",
                "narration_focus": "Innovation introduction"
            },
            {
                "scene": 2,
                "prompt": "Close-up of precision manufacturing, quality metrics display",
                "narration_focus": "Technical excellence"
            },
            {
                "scene": 3,
                "prompt": "Before and after comparison, efficiency improvements, cost savings",
                "narration_focus": "Value proposition"
            },
            {
                "scene": 4,
                "prompt": "Futuristic expansion vision, partnership opportunities",
                "narration_focus": "Investment opportunity"
            }
        ],
        "default_duration": 45
    },

    # Agriculture Templates
    {
        "name": "Farm to Market",
        "description": "Showcase agricultural products from farm to consumer",
        "industry": "agriculture",
        "style": VideoStyle.STORYTELLING,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Beautiful agricultural landscape at sunrise, healthy crops, traditional farming",
                "narration_focus": "Heritage and authenticity"
            },
            {
                "scene": 2,
                "prompt": "Farmers at work, sustainable practices, organic certification",
                "narration_focus": "Quality and sustainability"
            },
            {
                "scene": 3,
                "prompt": "Harvesting and processing, modern equipment, food safety",
                "narration_focus": "Modern practices"
            },
            {
                "scene": 4,
                "prompt": "Products in market, happy customers, export potential",
                "narration_focus": "Market opportunity"
            }
        ],
        "default_duration": 45
    },
    {
        "name": "Agri-Tech Innovation",
        "description": "Modern agricultural technology and innovation",
        "industry": "agriculture",
        "style": VideoStyle.DYNAMIC,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Drone flying over fields, precision agriculture technology",
                "narration_focus": "Technology introduction"
            },
            {
                "scene": 2,
                "prompt": "Smart irrigation systems, data analytics dashboard, IoT sensors",
                "narration_focus": "Smart farming solutions"
            },
            {
                "scene": 3,
                "prompt": "Yield comparison charts, water savings, productivity gains",
                "narration_focus": "Results and impact"
            },
            {
                "scene": 4,
                "prompt": "Scaling vision, farmer partnerships, investment opportunity",
                "narration_focus": "Growth and investment"
            }
        ],
        "default_duration": 30
    },

    # Services Templates
    {
        "name": "Professional Services",
        "description": "Showcase professional service offerings and expertise",
        "industry": "services",
        "style": VideoStyle.CORPORATE,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Modern office space, professional team, corporate environment",
                "narration_focus": "Company introduction"
            },
            {
                "scene": 2,
                "prompt": "Team collaboration, client meetings, service delivery",
                "narration_focus": "Services and expertise"
            },
            {
                "scene": 3,
                "prompt": "Client testimonials, success stories, case studies",
                "narration_focus": "Track record"
            },
            {
                "scene": 4,
                "prompt": "Growth metrics, expansion plans, partnership opportunities",
                "narration_focus": "Growth and opportunity"
            }
        ],
        "default_duration": 30
    },
    {
        "name": "Tech Startup Pitch",
        "description": "Dynamic pitch for technology-focused service businesses",
        "industry": "services",
        "style": VideoStyle.DYNAMIC,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Problem visualization, pain points, market gap",
                "narration_focus": "Problem statement"
            },
            {
                "scene": 2,
                "prompt": "Solution demo, app interface, technology showcase",
                "narration_focus": "Solution"
            },
            {
                "scene": 3,
                "prompt": "User growth charts, revenue metrics, market traction",
                "narration_focus": "Traction"
            },
            {
                "scene": 4,
                "prompt": "Team photos, advisors, funding ask, contact info",
                "narration_focus": "Team and ask"
            }
        ],
        "default_duration": 60
    },

    # Retail Templates
    {
        "name": "Retail Store Showcase",
        "description": "Showcase retail business and product range",
        "industry": "retail",
        "style": VideoStyle.STORYTELLING,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Store exterior, welcoming entrance, brand signage",
                "narration_focus": "Brand introduction"
            },
            {
                "scene": 2,
                "prompt": "Store interior, product displays, shopping experience",
                "narration_focus": "Product range"
            },
            {
                "scene": 3,
                "prompt": "Customers shopping, staff assistance, checkout experience",
                "narration_focus": "Customer experience"
            },
            {
                "scene": 4,
                "prompt": "Expansion plans, new locations, franchise opportunities",
                "narration_focus": "Growth plans"
            }
        ],
        "default_duration": 30
    },
    {
        "name": "E-commerce Launch",
        "description": "Launch pitch for online retail businesses",
        "industry": "retail",
        "style": VideoStyle.DYNAMIC,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Website/app interface, product catalog, easy navigation",
                "narration_focus": "Platform introduction"
            },
            {
                "scene": 2,
                "prompt": "Product highlights, unique offerings, competitive pricing",
                "narration_focus": "Product value"
            },
            {
                "scene": 3,
                "prompt": "Order fulfillment, delivery network, customer reviews",
                "narration_focus": "Operations excellence"
            },
            {
                "scene": 4,
                "prompt": "Growth metrics, market expansion, investment opportunity",
                "narration_focus": "Growth and funding"
            }
        ],
        "default_duration": 45
    },

    # General Templates
    {
        "name": "Investor Pitch Deck",
        "description": "Standard investor pitch format for any industry",
        "industry": None,
        "style": VideoStyle.CORPORATE,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Problem statement visualization, market pain point",
                "narration_focus": "Problem"
            },
            {
                "scene": 2,
                "prompt": "Solution demonstration, product/service in action",
                "narration_focus": "Solution"
            },
            {
                "scene": 3,
                "prompt": "Market size, target customers, competitive advantage",
                "narration_focus": "Market opportunity"
            },
            {
                "scene": 4,
                "prompt": "Business model, revenue streams, unit economics",
                "narration_focus": "Business model"
            },
            {
                "scene": 5,
                "prompt": "Traction metrics, growth charts, milestones",
                "narration_focus": "Traction"
            },
            {
                "scene": 6,
                "prompt": "Team photos, backgrounds, advisors",
                "narration_focus": "Team"
            },
            {
                "scene": 7,
                "prompt": "Funding ask, use of funds, contact information",
                "narration_focus": "Ask"
            }
        ],
        "default_duration": 120
    },
    {
        "name": "Loan Application",
        "description": "Pitch format optimized for bank loan applications",
        "industry": None,
        "style": VideoStyle.CORPORATE,
        "scene_prompts": [
            {
                "scene": 1,
                "prompt": "Business establishment, history, founder introduction",
                "narration_focus": "Business overview"
            },
            {
                "scene": 2,
                "prompt": "Current operations, facilities, equipment",
                "narration_focus": "Current state"
            },
            {
                "scene": 3,
                "prompt": "Financial statements, revenue history, profitability",
                "narration_focus": "Financial health"
            },
            {
                "scene": 4,
                "prompt": "Loan purpose, expansion plans, new equipment",
                "narration_focus": "Loan purpose"
            },
            {
                "scene": 5,
                "prompt": "Projected returns, repayment plan, collateral",
                "narration_focus": "Repayment capacity"
            }
        ],
        "default_duration": 60
    }
]


async def seed_templates():
    """Seed default templates into database."""
    engine = create_async_engine(settings.DATABASE_URL)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with async_session() as db:
        for template_data in DEFAULT_TEMPLATES:
            template = VideoTemplate(
                name=template_data["name"],
                description=template_data["description"],
                industry=template_data["industry"],
                style=template_data["style"],
                scene_prompts=template_data["scene_prompts"],
                default_duration=template_data["default_duration"],
                is_active=True,
                is_premium=template_data["default_duration"] > 60
            )
            db.add(template)

        await db.commit()
        print(f"Seeded {len(DEFAULT_TEMPLATES)} templates successfully!")

    await engine.dispose()


if __name__ == "__main__":
    import asyncio
    asyncio.run(seed_templates())
