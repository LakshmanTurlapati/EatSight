import base64
import json
from typing import Dict, Optional
import openai
from ..config import get_settings

settings = get_settings()


class AIService:
    @staticmethod
    def _get_client():
        """Initialize OpenAI client with XAI base URL."""
        return openai.OpenAI(
            api_key=settings.XAI_API_KEY,
            base_url="https://api.x.ai/v1"
        )

    @staticmethod
    def _get_media_type(image_path: str) -> str:
        """Determine image type from file extension."""
        if image_path.lower().endswith(".png"):
            return "image/png"
        elif image_path.lower().endswith(".gif"):
            return "image/gif"
        elif image_path.lower().endswith(".webp"):
            return "image/webp"
        return "image/jpeg"

    @staticmethod
    def analyze_food_image(image_path: str) -> Dict:
        """
        Analyze a food image using XAI Grok vision model.
        Returns JSON with dish info, ingredients, cooking loss, added oil, and sodium.
        """
        client = AIService._get_client()

        # Read image and encode to base64
        with open(image_path, "rb") as image_file:
            image_data = base64.standard_b64encode(image_file.read()).decode("utf-8")

        media_type = AIService._get_media_type(image_path)

        try:
            response = client.chat.completions.create(
                model="grok-4-1-fast-reasoning",
                max_tokens=1500,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:{media_type};base64,{image_data}"
                                }
                            },
                            {
                                "type": "text",
                                "text": """Analyze this food image and return a JSON response.

STEP 1: Identify the dish
- Look at the overall appearance, colors, presentation, and plating style
- Identify the specific dish name (e.g., "Chicken Dum Biryani", not just "rice dish")
- Determine the cuisine type from the dish's characteristics

STEP 2: List ALL ingredients
Based on the dish you identified, list ALL ingredients that would be in this dish, including:
- Main visible ingredients (rice, meat on surface, vegetables)
- Hidden/mixed ingredients (meat buried under rice, vegetables in sauce, layers)
- Standard cooking ingredients for this dish type (onions, garlic, ginger, tomatoes)
- Cooking fats used in preparation (oil, ghee, butter)
- Common garnishes for this dish type

CRITICAL: If you identify a dish by name (e.g., "Chicken Biryani", "Butter Chicken", "Beef Stew"), you MUST include the main protein/ingredient even if not clearly visible on the surface - it is integral to the dish.

Return JSON:
{
  "dishName": "Specific dish name",
  "cuisine": "Cuisine type (Indian, American, Italian, Mexican, Chinese, Japanese, Mediterranean, etc.)",
  "ingredients": [
    {"name": "ingredient name", "grams": estimated_grams},
    ...
  ],
  "cookingLoss": 0.0-1.0 (moisture loss during cooking, typically 0.15-0.30),
  "addedOilTsp": teaspoons of cooking oil/fat used,
  "addedSodiumMg": mg of salt/sodium added during cooking
}

Ingredient naming guidelines:
- Be specific: "chicken thigh cooked", "beef chuck cooked", not just "chicken" or "beef"
- Include cooking state: "onion fried", "tomato cooked", "rice basmati cooked"
- Use cuisine-specific terms: "ghee", "paneer", "tofu", "mozzarella"

Portion estimation guidelines:
- Base estimates on visible portion size and typical serving amounts
- Biryani/rice dishes: 150-250g rice, 100-150g meat, 40-60g onions
- Curries: 150-200g meat/protein, 100-150g sauce base (tomato, onion, cream)
- Salads: 100-150g greens, 50-100g toppings
- Include small but important ingredients (garlic 5-10g, ginger 5-10g, herbs 5-15g)

Only return valid JSON, no other text."""
                            }
                        ],
                    }
                ],
            )

            response_text = response.choices[0].message.content

            # Try to extract JSON from response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = response_text[json_start:json_end]
                return json.loads(json_str)

        except openai.APIError as e:
            print(f"XAI API Error: {e}")
        except openai.RateLimitError:
            print("XAI Rate limit exceeded")
        except json.JSONDecodeError as e:
            print(f"JSON parsing error: {e}")
        except Exception as e:
            print(f"Unexpected error during food image analysis: {e}")

        # Return mock data if API call or parsing fails
        return {
            "dishName": "Unknown Dish",
            "cuisine": "Unknown",
            "ingredients": [
                {"name": "unknown ingredient", "grams": 100}
            ],
            "cookingLoss": 0.1,
            "addedOilTsp": 0,
            "addedSodiumMg": 0
        }

    @staticmethod
    def generate_health_summary(
        dish_name: str,
        cuisine: str,
        calories: float,
        protein: float,
        carbs: float,
        fat: float,
        fiber: float,
        sugar: float,
        saturated_fat: float,
        sodium: float
    ) -> Optional[str]:
        """
        Generate a health summary for the analyzed meal using AI.
        Returns 3-4 sentences about nutritional pros/cons.
        """
        client = AIService._get_client()

        # Calculate Daily Value percentages
        dv_fat = (fat / 78) * 100
        dv_saturated_fat = (saturated_fat / 20) * 100
        dv_carbs = (carbs / 275) * 100
        dv_fiber = (fiber / 28) * 100
        dv_protein = (protein / 50) * 100
        dv_sodium = (sodium / 2300) * 100

        prompt = f"""Provide a brief, balanced health assessment (3-4 sentences) for this meal:

Dish: {dish_name} ({cuisine} cuisine)

Nutritional Content:
- Calories: {calories:.0f} kcal
- Protein: {protein:.1f}g ({dv_protein:.0f}% DV)
- Carbohydrates: {carbs:.1f}g ({dv_carbs:.0f}% DV)
- Total Fat: {fat:.1f}g ({dv_fat:.0f}% DV)
- Saturated Fat: {saturated_fat:.1f}g ({dv_saturated_fat:.0f}% DV)
- Fiber: {fiber:.1f}g ({dv_fiber:.0f}% DV)
- Sugar: {sugar:.1f}g
- Sodium: {sodium:.0f}mg ({dv_sodium:.0f}% DV)

Guidelines:
- Be objective and balanced (mention both pros and cons)
- Focus on significant nutritional aspects
- Consider typical dietary goals (adequate protein, moderate fat, good fiber)
- Flag any very high values (>50% DV for fat, sodium, or saturated fat)
- Mention if it's a good source of protein or fiber
- Keep it factual, not preachy
- Do not use bullet points, write in paragraph form
- Return only the summary text, no formatting or quotes"""

        try:
            response = client.chat.completions.create(
                model="grok-4-1-fast-reasoning",
                max_tokens=300,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            print(f"Error generating health summary: {e}")
            return None
