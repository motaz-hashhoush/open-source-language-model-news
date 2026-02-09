"""
Example test script for the Arabic News Analysis API
"""
import requests

# Example 1: Short news
example1 = {
    "title": "جامعة المهرة تحتفل بتخرج الدفعة الثانية من طلابها",
    "content": "احتفلت جامعة المهرة اليوم بتخريج الدفعة الثانية من طلابها في مختلف التخصصات",
    "max_tokens": 300
}

# Example 2: Economic news
example2 = {
    "title": "أسعار النفط تواصل التراجع",
    "content": """واصلت العقود الآجلة للنفط الخام الأمريكي تراجعها، اليوم الجمعة، مع انحسار المخاوف من اضطراب الإمدادات في الشرق الأوسط.
وانخفضت العقود الآجلة لخام برنت 50 سنتا أو 0.74 بالمائة إلى 67.05 دولار للبرميل بعد أن تراجعت عند التسوية في الجلسة السابقة 2.75 بالمائة.
ووصل سعر خام غرب تكساس الوسيط الأمريكي إلى 62.77 دولار للبرميل بانخفاض 52 سنتا أو 0.82 بالمائة، بعد إغلاقه أمس الخميس على هبوط 2.84 بالمائة.""",
    "max_tokens": 300
}

def test_api(example_data):
    url = "http://localhost:8000/api/v1/tags"
    response = requests.post(url, json=example_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

if __name__ == "__main__":
    print("Testing Arabic News Analysis API\n")
    print("Example 1: Short news")
    test_api(example1)
    
    print("\nExample 2: Economic news")
    test_api(example2)
