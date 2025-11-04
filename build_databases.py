# build_hierarchical_db.py (v2.0 - يحافظ على جميع البيانات)

import json
import os
import glob
from collections import defaultdict

# --- مسارات الملفات ---
SOURCE_DIR = "small_talk_data"
OUTPUT_DIR = "final_databases"
DB_FILE = os.path.join(OUTPUT_DIR, "hierarchical_db.json")

# --- قائمة التنظيف (فقط للردود، للحفاظ على الاحترافية) ---
RESPONSE_BLACKLIST = ["هههههه", "يا لهوى عليك"]

stats = defaultdict(int)

def build_database():
    """
    يبني قاعدة بيانات هرمية تحافظ على العلاقة بين المفاهيم والردود،
    مع الحفاظ على جميع المدخلات غير الفارغة.
    """
    input_to_concept_map = {}
    concept_to_responses_map = {}
    
    if not os.path.isdir(SOURCE_DIR):
        print(f"❌ خطأ: المجلد '{SOURCE_DIR}' غير موجود.")
        return

    json_files = glob.glob(os.path.join(SOURCE_DIR, "*.json"))
    print(f"🔍 تم العثور على {len(json_files)} ملف JSON للمعالجة...")

    for filepath in json_files:
        try:
            print(f"  -> 📖 جاري معالجة الملف: {os.path.basename(filepath)}...")
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)

            entries_list = []
            if isinstance(data, list):
                entries_list = data
            elif isinstance(data, dict) and "data" in data:
                for category_entries in data["data"].values():
                    if isinstance(category_entries, list):
                        entries_list.extend(category_entries)
            
            for entry in entries_list:
                concept_id = entry.get("id")
                # **الإصلاح: التعامل مع كل أنواع المدخلات**
                inputs = entry.get("inputs", []) or entry.get("attack_vectors", [])
                responses = entry.get("responses", [])

                if not concept_id or not inputs or not responses:
                    stats['skipped_entries'] += 1
                    continue

                # تنظيف الردود وتخزينها مرة واحدة لكل مفهوم
                valid_responses = [resp.strip() for resp in responses if resp.strip() and resp not in RESPONSE_BLACKLIST]
                if valid_responses:
                    # **الإصلاح: دمج الردود إذا كان المفهوم موجودًا بالفعل**
                    if concept_id in concept_to_responses_map:
                        existing = set(concept_to_responses_map[concept_id])
                        existing.update(valid_responses)
                        concept_to_responses_map[concept_id] = list(existing)
                    else:
                        concept_to_responses_map[concept_id] = valid_responses

                # ربط كل مدخل صالح بمعرف المفهوم
                for user_input in inputs:
                    stats['total_inputs_read'] += 1
                    cleaned_input = user_input.strip().lower()
                    
                    # **الإصلاح: الشرط الوحيد للحذف هو أن يكون المدخل فارغًا**
                    if cleaned_input:
                        if cleaned_input not in input_to_concept_map:
                            input_to_concept_map[cleaned_input] = concept_id
                            stats['unique_inputs_mapped'] += 1
                        else:
                            # تجاهل المدخلات المكررة فقط
                            stats['duplicate_inputs_skipped'] += 1
                    else:
                        stats['rejected_as_empty'] += 1
        except Exception as e:
            print(f"❌ خطأ فادح أثناء معالجة الملف {os.path.basename(filepath)}: {e}")

    # تجميع كل شيء في كائن واحد للحفظ
    final_db = {
        "input_map": input_to_concept_map,
        "response_map": concept_to_responses_map
    }

    # حفظ قاعدة البيانات
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(final_db, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"❌ خطأ أثناء حفظ ملف الإخراج: {e}")
        return

    # طباعة التقرير النهائي
    print("\n" + "="*50)
    print("📊 تقرير بناء قاعدة البيانات الهرمية (الجامع الشامل) 📊")
    print("="*50)
    print(f"📂 الملفات التي تمت معالجتها: {len(json_files)}")
    print(f"📉 إجمالي المدخلات التي تمت قراءتها: {stats['total_inputs_read']}")
    print(f"🔗 إجمالي المفاهيم الفريدة (التي لها ردود): {len(concept_to_responses_map)}")
    print(f"✅ إجمالي المدخلات الفريدة التي تم ربطها: {len(input_to_concept_map)}")
    print(f"🔄 المدخلات المكررة التي تم تخطيها: {stats['duplicate_inputs_skipped']}")
    print(f"❌ المدخلات المرفوضة (فارغة فقط): {stats['rejected_as_empty']}")
    print("="*50)
    print(f"\n🎉 اكتملت العملية! تم إنشاء الملف في: '{DB_FILE}'")

if __name__ == "__main__":
    build_database()
