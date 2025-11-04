#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مثال لاستخدام قاعدة بيانات الشكر والتقدير - OpenSoft
مثال تطبيقي شامل لكيفية استخدام قاعدة البيانات في نظام الدعم الفني
"""

import json
import random
import re
from typing import List, Dict, Any, Optional

class OpenSoftThanksProcessor:
    """
    معالج الشكر والتقدير لـ OpenSoft
    هذا الكلاس يوضح كيفية استخدام قاعدة بيانات الشكر والتقدير
    """
    
    def __init__(self, database_path: str):
        """تحميل قاعدة البيانات"""
        try:
            with open(database_path, 'r', encoding='utf-8') as f:
                self.data = json.load(f)
            print(f"✅ تم تحميل قاعدة البيانات بنجاح")
            print(f"📊 عدد المفاهيم: {len(self.data['data']['thanks'])}")
        except Exception as e:
            print(f"❌ خطأ في تحميل قاعدة البيانات: {e}")
            self.data = None
    
    def get_statistics(self) -> Dict[str, Any]:
        """إحصائيات قاعدة البيانات"""
        if not self.data:
            return {}
        
        thanks_concepts = self.data['data']['thanks']
        total_inputs = sum(len(concept['inputs']) for concept in thanks_concepts)
        total_responses = sum(len(concept['responses']) for concept in thanks_concepts)
        
        return {
            'total_concepts': len(thanks_concepts),
            'total_inputs': total_inputs,
            'total_responses': total_responses,
            'avg_inputs_per_concept': total_inputs / len(thanks_concepts),
            'avg_responses_per_concept': total_responses / len(thanks_concepts),
            'metadata': self.data['metadata']
        }
    
    def normalize_text(self, text: str) -> str:
        """تنظيف وتطبيع النص للمطابقة"""
        # إزالة التشكيل
        text = re.sub(r'[ًٌٍَُِّْ]', '', text)
        # تحويل الألف إلى همزة
        text = re.sub(r'[أإآء]', 'ا', text)
        # تحويل الياء
        text = re.sub(r'[يىئ]', 'ي', text)
        # تحويل التاء المربوطة
        text = re.sub(r'[ة]', 'ه', text)
        # تنظيف المسافات
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def find_matching_concept(self, user_input: str) -> Optional[Dict[str, Any]]:
        """البحث عن المفهوم المطابق للمدخل"""
        if not self.data:
            return None
        
        normalized_input = self.normalize_text(user_input.lower())
        thanks_concepts = self.data['data']['thanks']
        
        for concept in thanks_concepts:
            for input_variant in concept['inputs']:
                normalized_variant = self.normalize_text(input_variant.lower())
                
                # مطابقة كاملة
                if normalized_input == normalized_variant:
                    return concept
                
                # مطابقة جزئية (الكلمة الرئيسية موجودة)
                if len(normalized_input) > 3 and len(normalized_variant) > 3:
                    if normalized_input in normalized_variant or normalized_variant in normalized_input:
                        return concept
                
                # مطابقة بالتقارب النصي
                if self._calculate_similarity(normalized_input, normalized_variant) > 0.8:
                    return concept
        
        return None
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """حساب التشابه بين نصين"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union) if union else 0.0
    
    def get_response(self, user_input: str, preferred_style: str = "random") -> str:
        """الحصول على رد مناسب للمدخل"""
        concept = self.find_matching_concept(user_input)
        
        if not concept:
            return "شكراً لك على تواصلك معنا. كيف يمكنني مساعدتك اليوم؟"
        
        responses = concept['responses']
        
        if preferred_style == "random":
            return random.choice(responses)
        elif preferred_style == "first":
            return responses[0]
        elif preferred_style == "professional":
            # اختيار الرد الأكثر احترافية
            professional_responses = [
                r for r in responses if any(word in r for word in 
                ["OpenSoft", "فريق", "خدمة", "دعم"])
            ]
            return random.choice(professional_responses) if professional_responses else responses[0]
        else:
            return random.choice(responses)
    
    def get_concept_by_id(self, concept_id: str) -> Optional[Dict[str, Any]]:
        """الحصول على مفهوم برقم التعريف"""
        if not self.data:
            return None
        
        for concept in self.data['data']['thanks']:
            if concept['id'] == concept_id:
                return concept
        return None
    
    def search_concepts(self, search_term: str) -> List[Dict[str, Any]]:
        """البحث عن المفاهيم بالكلمة المفتاحية"""
        if not self.data:
            return []
        
        results = []
        normalized_search = self.normalize_text(search_term.lower())
        
        for concept in self.data['data']['thanks']:
            # البحث في المفهوم
            if normalized_search in self.normalize_text(concept['concept'].lower()):
                results.append(concept)
                continue
            
            # البحث في المدخلات
            for input_variant in concept['inputs']:
                if normalized_search in self.normalize_text(input_variant.lower()):
                    results.append(concept)
                    break
            
            # البحث في العلامات
            for tag in concept['tags']:
                if normalized_search in tag.lower():
                    results.append(concept)
                    break
        
        return results
    
    def get_random_concept(self) -> Optional[Dict[str, Any]]:
        """الحصول على مفهوم عشوائي"""
        if not self.data:
            return None
        
        return random.choice(self.data['data']['thanks'])
    
    def simulate_conversation(self, conversation_examples: List[str]) -> None:
        """محاكاة محادثة كاملة"""
        print("🎭 محاكاة محادثة مع مساعد OpenSoft:")
        print("=" * 50)
        
        for i, user_input in enumerate(conversation_examples, 1):
            print(f"\n👤 المستخدم: {user_input}")
            
            # البحث عن المطابقة
            concept = self.find_matching_concept(user_input)
            if concept:
                print(f"🔍 تم العثور على مطابقة: {concept['concept']}")
            
            # الحصول على الرد
            response = self.get_response(user_input)
            print(f"🤖 مساعد OpenSoft: {response}")
            print("-" * 30)

def main():
    """الدالة الرئيسية - مثال على الاستخدام"""
    print("🎯 مثال لاستخدام قاعدة بيانات الشكر والتقدير - OpenSoft")
    print("=" * 60)
    
    # إنشاء معالج قاعدة البيانات
    processor = OpenSoftThanksProcessor('/workspace/thanks_complete.json')
    
    # عرض الإحصائيات
    stats = processor.get_statistics()
    print(f"\n📊 إحصائيات قاعدة البيانات:")
    print(f"   عدد المفاهيم: {stats['total_concepts']}")
    print(f"   إجمالي المدخلات: {stats['total_inputs']}")
    print(f"   إجمالي الردود: {stats['total_responses']}")
    print(f"   متوسط المدخلات: {stats['avg_inputs_per_concept']:.1f}")
    print(f"   متوسط الردود: {stats['avg_responses_per_concept']:.1f}")
    
    # أمثلة على المحادثة
    conversation_examples = [
        "السلام عليكم ورحمة الله وبركاته",
        "شكراً جزيلاً لك",
        "ما قصرت يا غالي",
        "الله يعطيك العافية",
        "تسلم يدك",
        "ممتاز جداً",
        "أشكرك من كل قلبي",
        "بارك الله فيك",
        "بيض الله وجهك",
        "thank you so much"
    ]
    
    print(f"\n🗣️ اختبار أنواع مختلفة من التحيات:")
    processor.simulate_conversation(conversation_examples)
    
    # اختبار البحث
    print(f"\n🔍 اختبار البحث:")
    search_results = processor.search_concepts("ممتاز")
    print(f"   البحث عن 'ممتاز': وجدت {len(search_results)} نتيجة")
    
    for i, result in enumerate(search_results[:3], 1):
        print(f"   {i}. {result['concept']} ({result['id']})")
    
    # عرض مفهوم عشوائي
    print(f"\n🎲 مثال على مفهوم عشوائي:")
    random_concept = processor.get_random_concept()
    if random_concept:
        print(f"   المفهوم: {random_concept['concept']}")
        print(f"   رقم التعريف: {random_concept['id']}")
        print(f"   عدد المدخلات: {len(random_concept['inputs'])}")
        print(f"   عدد الردود: {len(random_concept['responses'])}")
        print(f"   العلامات: {', '.join(random_concept['tags'][:3])}...")
    
    print(f"\n✅ انتهى العرض التوضيحي!")
    print(f"📚 للاستخدام في الإنتاج، يمكن دمج هذا الكلاس في نظام الدعم الفني")

if __name__ == "__main__":
    main()