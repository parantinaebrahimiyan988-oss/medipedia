from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "medipedia-class-project-key")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + str(BASE_DIR / "instance" / "medipedia.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Bookmark(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_type = db.Column(db.String(30), nullable=False)
    slug = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(160), nullable=False)

DISEASES = [
 {"slug":"hypertension","name":"Hypertension","category":"Cardiovascular","summary":"Persistently elevated blood pressure that can increase the risk of cardiovascular and kidney disease.","symptoms":"Often has no symptoms. Very high blood pressure may cause headache, visual changes, or chest discomfort.","causes":"Risk factors include age, family history, high-sodium diet, inactivity, tobacco use, and some medical conditions.","learning":"Blood pressure is recorded as systolic pressure over diastolic pressure. Diagnosis usually requires repeated, correctly performed measurements. Management may include lifestyle changes and prescribed medicines."},
 {"slug":"type-2-diabetes","name":"Type 2 Diabetes","category":"Endocrine","summary":"A metabolic condition in which the body does not use insulin effectively and blood glucose becomes elevated.","symptoms":"Increased thirst, frequent urination, fatigue, blurred vision; some people have no early symptoms.","causes":"A combination of genetic, metabolic, and lifestyle factors contributes to insulin resistance.","learning":"Common tests include fasting plasma glucose and HbA1c. Care may involve nutrition, physical activity, monitoring, and medication selected by a clinician."},
 {"slug":"asthma","name":"Asthma","category":"Respiratory","summary":"A chronic inflammatory airway condition associated with variable airflow limitation and airway sensitivity.","symptoms":"Wheezing, cough, chest tightness, and shortness of breath, often varying over time.","causes":"Triggers can include allergens, respiratory infections, exercise, smoke, and cold air.","learning":"Diagnosis commonly uses a history and lung-function testing. Inhaled medicines are central to many treatment plans; an individual action plan is important."},
 {"slug":"pneumonia","name":"Pneumonia","category":"Respiratory","summary":"An infection that inflames air sacs in one or both lungs.","symptoms":"Cough, fever, chills, chest pain with breathing, and shortness of breath.","causes":"It may be caused by bacteria, viruses, or fungi. The cause and severity influence treatment.","learning":"Assessment may include examination, oxygen measurement, and chest imaging. Treatment depends on the cause; severe breathing difficulty needs urgent care."},
 {"slug":"iron-deficiency-anemia","name":"Iron-deficiency Anemia","category":"Hematology","summary":"A reduction in healthy red blood cells caused by insufficient iron for hemoglobin production.","symptoms":"Fatigue, weakness, pale skin, dizziness, and shortness of breath on exertion.","causes":"Possible causes include blood loss, low dietary intake, or impaired iron absorption.","learning":"A complete blood count and iron studies can help identify it. The reason for iron deficiency should be evaluated rather than treating the laboratory result alone."},
 {"slug":"migraine","name":"Migraine","category":"Neurology","summary":"A neurological disorder characterized by recurrent headache attacks and associated symptoms.","symptoms":"Moderate to severe headache, nausea, and sensitivity to light or sound; some people experience aura.","causes":"Triggers vary and may include sleep disruption, stress, hormonal changes, and certain foods.","learning":"Diagnosis is usually clinical. A headache diary can help identify patterns. Sudden severe headache or new neurological deficits require urgent assessment."},
 {"slug":"osteoarthritis","name":"Osteoarthritis","category":"Musculoskeletal","summary":"A joint disorder involving changes to cartilage and other joint tissues.","symptoms":"Joint pain with activity, stiffness after rest, and reduced range of motion.","causes":"Risk factors include aging, prior joint injury, genetics, and mechanical loading.","learning":"Management can include tailored exercise, physical therapy, weight management when appropriate, and clinician-guided pain relief."},
 {"slug":"gastroesophageal-reflux","name":"Gastroesophageal Reflux","category":"Digestive","summary":"Backflow of stomach contents into the esophagus, sometimes causing troublesome symptoms.","symptoms":"Heartburn, sour taste, regurgitation, and symptoms after meals or when lying down.","causes":"Contributors can include a weak lower esophageal sphincter, certain foods, large meals, and some medicines.","learning":"Lifestyle adjustments and acid-reducing medicines may help. Difficulty swallowing, bleeding, or unexplained weight loss needs medical evaluation."},
 {"slug":"hypothyroidism","name":"Hypothyroidism","category":"Endocrine","summary":"A condition in which the thyroid gland does not produce enough thyroid hormone.","symptoms":"Fatigue, cold intolerance, constipation, dry skin, and slowed heart rate may occur.","causes":"Common causes include autoimmune thyroiditis, thyroid surgery, and certain treatments.","learning":"TSH and free T4 blood tests help assess thyroid function. Treatment and monitoring should be guided by a healthcare professional."},
 {"slug":"urinary-tract-infection","name":"Urinary Tract Infection","category":"Renal and urinary","summary":"An infection affecting part of the urinary tract, commonly the bladder.","symptoms":"Burning with urination, urgency, frequency, and lower abdominal discomfort.","causes":"Most uncomplicated infections are caused by bacteria entering the urinary tract.","learning":"Evaluation depends on symptoms and risk factors; urine testing may be used. Fever, flank pain, pregnancy, or worsening symptoms require prompt clinical advice."},
 {"slug":"eczema","name":"Atopic Eczema","category":"Dermatology","summary":"A chronic inflammatory skin condition associated with dry, itchy, and sensitive skin.","symptoms":"Itchy, dry, inflamed patches that may become thickened from repeated scratching.","causes":"Genetic barrier differences and immune responses interact with environmental factors.","learning":"Skin care, moisturizers, trigger reduction, and prescribed anti-inflammatory treatments can help control flares."},
 {"slug":"depression","name":"Depression","category":"Mental health","summary":"A mood disorder involving persistent low mood or loss of interest that affects daily functioning.","symptoms":"Low mood, reduced interest, sleep or appetite changes, low energy, and difficulty concentrating.","causes":"Biological, psychological, and social factors can contribute.","learning":"Assessment considers symptom duration, severity, and functioning. Effective support can include psychotherapy, medication, and social support. Immediate danger or thoughts of self-harm require urgent local help."}
]

ANATOMY = [
 {"slug":"skeletal","name":"Skeletal System","category":"Body systems","summary":"The framework of bones, cartilage, ligaments, and joints that supports and protects the body.","key":"Major functions include support, protection, movement with muscles, mineral storage, and blood-cell production in bone marrow.","structures":"Axial skeleton: skull, vertebral column, and thoracic cage. Appendicular skeleton: limbs and their girdles.","clinical":"Fractures, osteoporosis, and joint disorders are common topics in clinical anatomy."},
 {"slug":"muscular","name":"Muscular System","category":"Body systems","summary":"Skeletal, smooth, and cardiac muscle tissues produce movement and maintain body functions.","key":"Skeletal muscle is generally voluntary; smooth muscle is found in many hollow organs; cardiac muscle forms the heart wall.","structures":"Muscles, tendons, fascial compartments, and neuromuscular junctions.","clinical":"Muscle strain, weakness, and neuromuscular disorders are important clinical themes."},
 {"slug":"nervous","name":"Nervous System","category":"Body systems","summary":"A communication network that detects information, processes it, and coordinates responses.","key":"The central nervous system includes the brain and spinal cord. The peripheral nervous system includes nerves and ganglia.","structures":"Cerebrum, cerebellum, brainstem, spinal cord, cranial nerves, and spinal nerves.","clinical":"Stroke, peripheral neuropathy, and spinal cord injury illustrate the importance of neuroanatomy."},
 {"slug":"cardiovascular","name":"Cardiovascular System","category":"Body systems","summary":"The heart and blood vessels circulate blood to deliver oxygen and nutrients and remove waste.","key":"The heart has four chambers. Arteries carry blood away from the heart; veins return blood to it.","structures":"Heart, arteries, veins, capillaries, and blood.","clinical":"Hypertension, coronary artery disease, and heart failure are key clinical topics."},
 {"slug":"respiratory","name":"Respiratory System","category":"Body systems","summary":"The airways and lungs move air and allow gas exchange between air and blood.","key":"Air travels through the conducting zone to the respiratory zone, where alveoli provide a large exchange surface.","structures":"Nasal cavity, pharynx, larynx, trachea, bronchi, bronchioles, and lungs.","clinical":"Asthma, pneumonia, and chronic obstructive pulmonary disease relate to respiratory anatomy."},
 {"slug":"digestive","name":"Digestive System","category":"Body systems","summary":"The gastrointestinal tract and accessory organs process food, absorb nutrients, and eliminate waste.","key":"Most nutrient absorption occurs in the small intestine. The liver, pancreas, and gallbladder support digestion.","structures":"Mouth, esophagus, stomach, small intestine, large intestine, liver, pancreas, and gallbladder.","clinical":"Reflux, peptic ulcer disease, hepatitis, and inflammatory bowel disease are related topics."},
 {"slug":"urinary","name":"Urinary System","category":"Body systems","summary":"The kidneys filter blood, regulate fluid and electrolyte balance, and produce urine.","key":"Nephrons are the functional units of the kidneys. Urine passes through ureters to the bladder and exits through the urethra.","structures":"Kidneys, ureters, urinary bladder, and urethra.","clinical":"Urinary infections, kidney stones, and chronic kidney disease are common clinical subjects."},
 {"slug":"endocrine","name":"Endocrine System","category":"Body systems","summary":"Hormone-producing glands regulate metabolism, growth, reproduction, and homeostasis.","key":"Hormones travel through blood to target cells with matching receptors. Feedback loops help regulate secretion.","structures":"Pituitary, thyroid, parathyroids, adrenal glands, pancreatic islets, ovaries, and testes.","clinical":"Diabetes, thyroid disorders, and adrenal disorders are core endocrine topics."}
]

DRUGS = [
 {"slug":"paracetamol","name":"Paracetamol (Acetaminophen)","class":"Analgesic and antipyretic","use":"Commonly used for mild to moderate pain and fever.","safety":"Excessive doses can cause severe liver injury. Check combination products to avoid taking multiple products containing paracetamol."},
 {"slug":"ibuprofen","name":"Ibuprofen","class":"Non-steroidal anti-inflammatory drug (NSAID)","use":"Used for pain, fever, and inflammation in suitable patients.","safety":"May irritate the stomach and affect kidney function or cardiovascular risk. Not suitable for everyone, including some people with ulcers, kidney disease, or certain stages of pregnancy."},
 {"slug":"amoxicillin","name":"Amoxicillin","class":"Penicillin antibiotic","use":"Prescribed for selected bacterial infections when the organism is expected or confirmed to be susceptible.","safety":"Does not treat viral infections. Allergy history and clinician-directed dosing matter; do not use leftover antibiotics."},
 {"slug":"metformin","name":"Metformin","class":"Biguanide antidiabetic","use":"Commonly used as a glucose-lowering medicine in type 2 diabetes.","safety":"Gastrointestinal effects are common. Kidney function and acute illness considerations should be reviewed by a clinician."},
 {"slug":"salbutamol","name":"Salbutamol (Albuterol)","class":"Short-acting beta-2 agonist bronchodilator","use":"Provides relief of bronchospasm in conditions such as asthma.","safety":"May cause tremor or palpitations. Frequent need for a reliever inhaler suggests the treatment plan needs review."},
 {"slug":"omeprazole","name":"Omeprazole","class":"Proton pump inhibitor","use":"Reduces stomach acid and is used for selected acid-related conditions.","safety":"Long-term use should be periodically reviewed. Persistent or alarm symptoms require medical assessment."},
 {"slug":"cetirizine","name":"Cetirizine","class":"Second-generation antihistamine","use":"Used to relieve allergic rhinitis and urticaria symptoms.","safety":"Can cause drowsiness in some people. Avoid combining with sedating substances without professional advice."},
 {"slug":"levothyroxine","name":"Levothyroxine","class":"Thyroid hormone replacement","use":"Replaces thyroid hormone in hypothyroidism.","safety":"Dose is individualized and monitored with blood tests. Consistent timing and separation from certain supplements may be important."},
 {"slug":"atorvastatin","name":"Atorvastatin","class":"HMG-CoA reductase inhibitor (statin)","use":"Lowers LDL cholesterol and reduces cardiovascular risk in appropriate patients.","safety":"Report unexplained muscle pain or weakness. Pregnancy and drug interactions require clinician review."},
 {"slug":"insulin","name":"Insulin","class":"Hormone / glucose-lowering medicine","use":"Used in type 1 diabetes and in selected people with type 2 diabetes or other conditions.","safety":"Can cause hypoglycemia. Product type, timing, storage, and dose must follow an individualized care plan."}
]

QUIZ = [
 {"q":"Which organ pumps blood through the systemic circulation?","options":["Liver","Heart","Kidney","Lung"],"answer":1,"why":"The heart generates the pressure that drives blood through the pulmonary and systemic circulations."},
 {"q":"What is the functional unit of the kidney?","options":["Alveolus","Neuron","Nephron","Osteon"],"answer":2,"why":"The nephron filters blood and modifies the filtrate to form urine."},
 {"q":"Which cells produce antibodies?","options":["Plasma cells","Platelets","Erythrocytes","Osteocytes"],"answer":0,"why":"Plasma cells are differentiated B lymphocytes that secrete antibodies."},
 {"q":"Where does most nutrient absorption occur?","options":["Esophagus","Stomach","Small intestine","Large intestine"],"answer":2,"why":"The small intestine has specialized surface structures that provide a large absorptive area."},
 {"q":"Which hormone lowers blood glucose?","options":["Glucagon","Insulin","Cortisol","Thyroxine"],"answer":1,"why":"Insulin promotes glucose uptake and storage, lowering blood glucose."},
 {"q":"Which structure is part of the central nervous system?","options":["Sciatic nerve","Spinal cord","Brachial plexus","Femoral nerve"],"answer":1,"why":"The central nervous system consists of the brain and spinal cord."},
 {"q":"What is the main site of gas exchange in the lungs?","options":["Trachea","Larynx","Alveoli","Main bronchi"],"answer":2,"why":"Alveoli have thin walls and close contact with capillaries for gas exchange."},
 {"q":"Which blood component is primarily responsible for clot formation?","options":["Platelets","Red blood cells","Albumin","Neutrophils"],"answer":0,"why":"Platelets adhere and aggregate at sites of vascular injury and support coagulation."},
 {"q":"Which bone protects the brain?","options":["Sternum","Cranium","Scapula","Femur"],"answer":1,"why":"The cranial bones form a protective case around the brain."},
 {"q":"Which type of muscle is found in the wall of the heart?","options":["Skeletal","Smooth","Cardiac","Voluntary"],"answer":2,"why":"Cardiac muscle is specialized striated muscle found in the myocardium."},
 {"q":"Which organ produces bile?","options":["Pancreas","Liver","Spleen","Kidney"],"answer":1,"why":"The liver produces bile; the gallbladder stores and concentrates it."},
 {"q":"Which vitamin is essential for normal blood clotting?","options":["Vitamin C","Vitamin D","Vitamin K","Vitamin B12"],"answer":2,"why":"Vitamin K is required for activation of several coagulation proteins."},
 {"q":"What does the term 'hypertension' mean?","options":["Low blood glucose","High blood pressure","Low body temperature","Fast breathing"],"answer":1,"why":"Hypertension refers to persistently elevated arterial blood pressure."},
 {"q":"Which cells carry oxygen using hemoglobin?","options":["Erythrocytes","Leukocytes","Platelets","Fibroblasts"],"answer":0,"why":"Red blood cells contain hemoglobin, which binds and transports oxygen."},
 {"q":"Which chamber pumps blood to the lungs?","options":["Left atrium","Left ventricle","Right atrium","Right ventricle"],"answer":3,"why":"The right ventricle pumps deoxygenated blood into the pulmonary artery toward the lungs."}
]

@app.context_processor
def inject_globals():
    return {"site_name": "MediPedia"}

@app.route("/")
def home():
    return render_template("home.html", diseases=DISEASES[:4], anatomy=ANATOMY[:4])

@app.route("/diseases")
def diseases():
    q = request.args.get("q", "").strip().lower()
    items = [d for d in DISEASES if not q or q in d["name"].lower() or q in d["category"].lower() or q in d["summary"].lower()]
    return render_template("listing.html", title="Diseases & Conditions", subtitle="Explore concise, student-friendly condition summaries.", items=items, kind="disease", query=q)

@app.route("/diseases/<slug>")
def disease_detail(slug):
    item = next((d for d in DISEASES if d["slug"] == slug), None)
    if not item: return redirect(url_for("diseases"))
    return render_template("detail.html", item=item, kind="disease")

@app.route("/anatomy")
def anatomy():
    q = request.args.get("q", "").strip().lower()
    items = [a for a in ANATOMY if not q or q in a["name"].lower() or q in a["summary"].lower()]
    return render_template("listing.html", title="Human Anatomy", subtitle="Review the major body systems and their key structures.", items=items, kind="anatomy", query=q)

@app.route("/anatomy/<slug>")
def anatomy_detail(slug):
    item = next((a for a in ANATOMY if a["slug"] == slug), None)
    if not item: return redirect(url_for("anatomy"))
    return render_template("detail.html", item=item, kind="anatomy")

@app.route("/drugs")
def drugs():
    q = request.args.get("q", "").strip().lower()
    items = [d for d in DRUGS if not q or q in d["name"].lower() or q in d["class"].lower() or q in d["use"].lower()]
    return render_template("listing.html", title="Drug Guide", subtitle="A basic educational overview of selected medicine groups.", items=items, kind="drug", query=q)

@app.route("/quiz")
def quiz():
    return render_template("quiz.html", count=len(QUIZ))

@app.route("/api/quiz", methods=["GET"])
def quiz_data():
    return jsonify([{"q":x["q"],"options":x["options"]} for x in QUIZ])

@app.route("/api/quiz/submit", methods=["POST"])
def quiz_submit():
    answers = request.get_json(silent=True) or {}
    results, score = [], 0
    for i, item in enumerate(QUIZ):
        selected = answers.get(str(i))
        correct = selected == item["answer"]
        score += int(correct)
        results.append({"correct":correct,"answer":item["answer"],"explanation":item["why"]})
    return jsonify({"score":score,"total":len(QUIZ),"results":results})

@app.route("/api/bookmark", methods=["POST"])
def bookmark():
    data = request.get_json(silent=True) or {}
    item_type, slug, title = data.get("type"), data.get("slug"), data.get("title")
    if not all([item_type, slug, title]):
        return jsonify({"ok":False,"message":"Missing bookmark information."}), 400
    existing = Bookmark.query.filter_by(item_type=item_type, slug=slug).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
        return jsonify({"ok":True,"saved":False,"message":"Bookmark removed."})
    db.session.add(Bookmark(item_type=item_type, slug=slug, title=title))
    db.session.commit()
    return jsonify({"ok":True,"saved":True,"message":"Saved to bookmarks."})

@app.route("/bookmarks")
def bookmarks():
    return render_template("bookmarks.html", items=Bookmark.query.order_by(Bookmark.title).all())

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        flash("Thank you. This class-project demo does not send or store messages.")
        return redirect(url_for("contact"))
    return render_template("contact.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

with app.app_context():
    (BASE_DIR / "instance").mkdir(exist_ok=True)
    db.create_all()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=False)
