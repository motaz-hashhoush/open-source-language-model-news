import requests
import json

url = "http://localhost:8000/api/v1/tags"

data = {
    "title": "جامعة المهرة تحتفل بتخرج الدفعة الثانية من طلابها",
    "content": "واصلت العقود الآجلة للنفط الخام الأمريكي تراجعها، اليوم الجمعة، مع انحسار المخاوف من اضطراب الإمدادات في الشرق الأوسط.وانخفضت العقود الآجلة لخام برنت 50 سنتا أو 0.74 بالمائة إلى 67.05 دولار للبرميل بعد أن تراجعت عند التسوية في الجلسة السابقة 2.75 بالمائة.ووصل سعر خام غرب تكساس الوسيط الأمريكي إلى 62.77 دولار للبرميل بانخفاض 52 سنتا أو 0.82 بالمائة، بعد إغلاقه أمس الخميس على هبوط 2.84 بالمائة.ويتجه الخامان لتسجيل أول تراجع أسبوعي في أكثر من شهر، وهما حاليا على انخفاض بأكثر من ثلاثة بالمائة عن أعلى مستوياتهما في ستة أشهر تقريبا المسجلة في أواخر يناير.",
    "max_tokens": 150
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
except Exception as e:
    print(f"Error: {e}")
    print(f"Response text: {response.text}")
