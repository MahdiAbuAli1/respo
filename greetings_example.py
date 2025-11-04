"""
مثال على استخدام قاعدة بيانات التحيات
This is an example of how to use the greetings database
"""

import json
import random
from typing import Dict, List, Optional

class GreetingsDB:
    def __init__(self, file_path: str = "greetings_complete.json"):
        """تهيئة قاعدة بيانات التحيات"""
        with open(file_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        
        self.greetings = self.data['data']['greetings']
        self.metadata = self.data['metadata']
        
    def get_greeting_by_id(self, greeting_id: str) -> Optional[Dict]:
        """الحصول على تحية بالمعرف"""
        for greeting in self.greetings:
            if greeting['id'] == greeting_id:
                return greeting
        return None
    
    def get_greeting_by_input(self, user_input: str) -> Optional[Dict]:
        """البحث عن تحية تطابق مدخل المستخدم"""
        user_input = user_input.strip().lower()
        
        for greeting in self.greetings:
            for input_text in greeting['inputs']:
                if user_input == input_text.strip().lower():
                    return greeting
        return None
    
    def get_random_greeting(self) -> Dict:
        """الحصول على تحية عشوائية"""
        return random.choice(self.greetings)
    
    def get_appropriate_response(self, greeting: Dict, include_question: bool = True) -> str:
        """الحصول على رد مناسب من التحية"""
        responses = greeting['responses']
        
        if include_question:
            # اختيار رد ينتهي بسؤال مفتوح
            question_responses = [r for r in responses if r.endswith('؟') or r.endswith('?')]
            if question_responses:
                return random.choice(question_responses)
        
        return random.choice(responses)
    
    def search_by_tags(self, tags: List[str]) -> List[Dict]:
        """البحث عن التحيات حسب الوسوم"""
        matching_greetings = []
        
        for greeting in self.greetings:
            greeting_tags = greeting.get('tags', [])
            if any(tag in greeting_tags for tag in tags):
                matching_greetings.append(greeting)
        
        return matching_greetings
    
    def get_all_tags(self) -> List[str]:
        """الحصول على جميع الوسوم المتاحة"""
        all_tags = set()
        for greeting in self.greetings:
            all_tags.update(greeting.get('tags', []))
        return sorted(list(all_tags))
    
    def process_user_greeting(self, user_input: str) -> Dict:
        """معالجة تحية المستخدم وإرجاع الرد المناسب"""
        # البحث عن التحية المطابقة
        greeting = self.get_greeting_by_input(user_input)
        
        if greeting:
            response = self.get_appropriate_response(greeting, include_question=True)
            return {
                "success": True,
                "matched_concept": greeting['concept'],
                "response": response,
                "tags": greeting['tags']
            }
        else:
            # رد افتراضي عند عدم العثور على تطابق
            return {
                "success": False,
                "response": "أهلاً وسهلاً بك في OpenSoft! أنا مساعد الدعم الفني، كيف يمكنني مساعدتك؟",
                "suggestion": "يمكنك المجيء بصيغة أكثر وضوحاً، مثل 'السلام عليكم' أو 'مرحباً' أو 'أهلاً وسهلاً'"
            }


def main():
    """مثال على الاستخدام"""
    # إنشاء مثيل من قاعدة البيانات
    db = GreetingsDB()
    
    print("=== مثال على استخدام قاعدة بيانات التحيات ===")
    print(f"إجمالي عدد التحيات: {len(db.greetings)}")
    print(f"الوسوم المتاحة: {len(db.get_all_tags())} وسم")
    
    # مثال 1: تحية مباشرة
    print("\n--- مثال 1: تحية مباشرة ---")
    test_input = "السلام عليكم"
    result = db.process_user_greeting(test_input)
    print(f"المستخدم: {test_input}")
    print(f"النظام: {result['response']}")
    
    # مثال 2: تحية بلهجة
    print("\n--- مثال 2: تحية بلهجة ---")
    test_input = "شلونك؟"
    result = db.process_user_greeting(test_input)
    print(f"المستخدم: {test_input}")
    print(f"النظام: {result['response']}")
    
    # مثال 3: تحية مختلطة
    print("\n--- مثال 3: تحية مختلطة (فرانكو) ---")
    test_input = "kifak?"
    result = db.process_user_greeting(test_input)
    print(f"المستخدم: {test_input}")
    print(f"النظام: {result['response']}")
    
    # مثال 4: البحث حسب الوسوم
    print("\n--- مثال 4: البحث حسب الوسوم ---")
    morning_greetings = db.search_by_tags(['morning_greeting'])
    if morning_greetings:
        random_morning = random.choice(morning_greetings)
        print(f"تحية صباح عشوائية: {random_morning['concept']}")
        print(f"مثال مدخل: {random_morning['inputs'][0]}")
    
    # مثال 5: إحصائيات
    print("\n--- مثال 5: إحصائيات ---")
    tags_count = {}
    for greeting in db.greetings:
        for tag in greeting['tags']:
            tags_count[tag] = tags_count.get(tag, 0) + 1
    
    print("أكثر الوسوم استخداماً:")
    sorted_tags = sorted(tags_count.items(), key=lambda x: x[1], reverse=True)
    for tag, count in sorted_tags[:10]:
        print(f"  {tag}: {count} مرة")


if __name__ == "__main__":
    main()
