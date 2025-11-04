# test_db.py (v1.0 - Isolated Tester for Hierarchical DB)

import json
import os
import random

# --- المسارات ---
# تأكد من أن هذا المسار صحيح بالنسبة لمكان تشغيل السكربت
DB_FILE_PATH = os.path.join("final_databases", "hierarchical_db.json")

def load_database(filepath: str) -> tuple[dict, dict] | tuple[None, None]:
    """
    يقوم بتحميل قاعدة البيانات الهرمية من ملف JSON.
    """
    print(f"[*] جاري تحميل قاعدة البيانات من: '{filepath}'...")
    try:
        if not os.path.exists(filepath):
            print(f"❌ خطأ: ملف قاعدة البيانات غير موجود في المسار المحدد.")
            return None, None
            
        with open(filepath, 'r', encoding='utf-8') as f:
            db_data = json.load(f)
            input_map = db_data.get("input_map", {})
            response_map = db_data.get("response_map", {})
            
            if not input_map or not response_map:
                print("❌ خطأ: قاعدة البيانات فارغة أو تفتقر إلى البنية المطلوبة ('input_map', 'response_map').")
                return None, None

            print(f"✅ تم تحميل قاعدة البيانات بنجاح.")
            print(f"   - عدد المدخلات الفريدة: {len(input_map)}")
            print(f"   - عدد المفاهيم الفريدة: {len(response_map)}")
            return input_map, response_map
    except Exception as e:
        print(f"❌ فشل تحميل قاعدة البيانات. الخطأ: {e}")
        return None, None

def run_test_session(input_map: dict, response_map: dict):
    """
    يبدأ جلسة اختبار تفاعلية في الطرفية.
    """
    print("\n" + "="*50)
    print("🚀 بدء جلسة الاختبار التفاعلية 🚀")
    print("   (اكتب 'خروج' لإنهاء الجلسة)")
    print("="*50 + "\n")

    while True:
        # 1. أخذ المدخل من المستخدم
        user_question = input("أنت: ")
        
        if user_question.lower() == 'خروج':
            print("\n[*] إنهاء الجلسة. إلى اللقاء!")
            break

        # 2. تنظيف المدخل بنفس طريقة النظام الرئيسي
        normalized_question = user_question.strip().lower()

        # 3. البحث في قاموس المدخلات
        concept_id = input_map.get(normalized_question)

        # 4. جلب الرد
        if concept_id and concept_id in response_map:
            # تم العثور على تطابق
            possible_responses = response_map[concept_id]
            chosen_response = random.choice(possible_responses)
            print(f"المساعد (من قاعدة البيانات): {chosen_response}\n")
        else:
            # لم يتم العثور على تطابق
            print("المساعد (محاكاة): لم أجد تطابقًا في قاعدة البيانات. سأمرر هذا السؤال إلى محرك البحث...\n")

if __name__ == "__main__":
    input_map, response_map = load_database(DB_FILE_PATH)
    
    if input_map and response_map:
        run_test_session(input_map, response_map)
    else:
        print("\n[!] تعذر بدء جلسة الاختبار بسبب فشل تحميل قاعدة البيانات.")

