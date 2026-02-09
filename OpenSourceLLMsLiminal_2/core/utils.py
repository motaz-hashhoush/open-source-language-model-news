import re
import json

def get_content_info(title: str, content: str) -> dict:
    """تحديد معلومات المحتوى بناءً على الطول
    
    Args:
        title: عنوان الخبر
        content: محتوى الخبر
    
    Returns:
        dict: معلومات المحتوى (نوع، عدد التاجز المطلوب)
    """
    total_length = len(title) + len(content)
    
    if total_length < 200:
        return {
            'type': 'قصير',
            'source_likely': 'تيليجرام/X',
            'min_tags': 3,
            'max_tags': 6,
            'description': 'محتوى قصير من وسائل التواصل'
        }
    elif total_length < 500:
        return {
            'type': 'متوسط',
            'source_likely': 'مختلط',
            'min_tags': 5,
            'max_tags': 8,
            'description': 'محتوى متوسط الطول'
        }
    else:
        return {
            'type': 'طويل',
            'source_likely': 'مواقع إخبارية',
            'min_tags': 8,
            'max_tags': 15,
            'description': 'محتوى طويل من المواقع الإخبارية'
        }

def clean_model_output(raw_output: str):
    """Clean model output by removing <think> tags, special tokens, and extracting only JSON"""
    cleaned = re.sub(r'<think>.*?</think>', '', raw_output, flags=re.DOTALL)
    cleaned = re.sub(r'<\|[^|]+\|>', '', cleaned)
    cleaned = cleaned.strip()
    json_match = re.search(r'\{[^{}]*\}', cleaned, re.DOTALL)
    
    if json_match:
        json_str = json_match.group(0)
        try:
            # Validate it's proper JSON
            parsed = json.loads(json_str)
            return parsed
        except json.JSONDecodeError:
            # If parsing fails, return the string
            return json_str
    
    return cleaned

def build_analysis_prompt(title: str, content: str, valid_categories: list) -> str:
    """بناء البرومبت لتحليل الأخبار"""
    content_info = get_content_info(title, content)
    min_tags = content_info['min_tags']
    max_tags = content_info['max_tags']
    content_desc = content_info['description']
    content_sample = content[:1800] if len(content) > 1800 else content
    
    prompt = f"""أنت نظام تحليل أخبار عربي.
مهمتك هي تحليل خبر فلسطيني وإرجاع نتيجة منظمة بصيغة JSON فقط.

---
المدخلات:
- العنوان: {title}
- المحتوى: {content_sample}
- نوع المحتوى: {content_desc}

---
المطلوب:
قم بالخطوات التالية بدقة:

1️⃣ حدد تصنيف الخبر (category):
- اختر تصنيفًا واحدًا فقط من القائمة التالية: {valid_categories}
- اختر التصنيف الذي يعكس الموضوع الرئيسي للخبر (سياسي، أمني، اقتصادي، اجتماعي، إنساني، إلخ).

2️⃣ استخرج الكلمات المفتاحية (tags):
- عدد الكلمات المفتاحية يجب أن يكون بين {min_tags} و {max_tags}.
- الكلمات يجب أن تكون مرتبطة مباشرة بمحتوى الخبر.
- استخدم اللغة العربية فقط.
- لا تستخدم جمل طويلة.
- استخدم (_) بدل المسافة بين الكلمات.
- لا تكرر نفس الكلمة بصيغ مختلفة.
- تجنب الكلمات العامة جدًا مثل: خبر، عاجل، اليوم.

---
صيغة الإخراج (إلزامية):
- أعد النتيجة بصيغة JSON فقط.
- لا تضف أي شرح أو نص خارج JSON.
- يجب أن يحتوي JSON على مفتاحين فقط: category و tags.

مثال صحيح للإخراج:
{{"category": "سياسة", "tags": ["فلسطين", "الضفة_الغربية", "الاحتلال", "القدس"]}}

❌ ممنوع:
- أي نص خارج JSON
- أي تعليقات
- أي شرح إضافي

ابدأ الآن وأعد JSON فقط:"""
    
    return prompt
