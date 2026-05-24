from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from google import genai
import json

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = "AIzaSyAV70GkC0jFgVEUucDoPtPYbAFH04yd2IY"
client = genai.Client(api_key=GEMINI_API_KEY)

SCHEMES_DB = [
    {
        "id": 1, "name": "PM Scholarship Scheme", "name_hi": "पीएम छात्रवृत्ति योजना",
        "category": "Education", "target": ["student"],
        "description": "Scholarships for children of ex-servicemen and ex-coast guard personnel for technical and professional courses.",
        "eligibility": "Children of ex-servicemen/ex-coast guards. Min 60% in 12th class.",
        "amount": "₹2,500 - ₹3,000 per month", "deadline": "October 31, 2025",
        "documents": ["Aadhaar Card", "12th Marksheet", "ESM Certificate", "Bank Passbook"],
        "apply_link": "https://scholarships.gov.in", "ministry": "Ministry of Defence",
        "tags": ["scholarship", "student", "education", "defence"]
    },
    {
        "id": 2, "name": "PM Kisan Samman Nidhi", "name_hi": "पीएम किसान सम्मान निधि",
        "category": "Agriculture", "target": ["farmer"],
        "description": "Direct income support of Rs.6000/year to small and marginal farmers in 3 equal installments.",
        "eligibility": "Small and marginal farmers with landholding up to 2 hectares.",
        "amount": "Rs.6,000 per year (Rs.2,000 every 4 months)", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Land Records", "Bank Passbook"],
        "apply_link": "https://pmkisan.gov.in", "ministry": "Ministry of Agriculture",
        "tags": ["farmer", "agriculture", "income", "kisan", "किसान"]
    },
    {
        "id": 3, "name": "Ayushman Bharat - PMJAY", "name_hi": "आयुष्मान भारत - पीएमजेएवाई",
        "category": "Health", "target": ["family", "citizen"],
        "description": "Health insurance cover of Rs.5 lakh per family per year for secondary and tertiary care hospitalization.",
        "eligibility": "Economically weaker sections as per SECC 2011 data.",
        "amount": "Rs.5 lakh health cover per family/year", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Ration Card", "Income Certificate"],
        "apply_link": "https://pmjay.gov.in", "ministry": "Ministry of Health",
        "tags": ["health", "insurance", "hospital", "medical", "family", "स्वास्थ्य"]
    },
    {
        "id": 4, "name": "Pradhan Mantri Awas Yojana", "name_hi": "प्रधानमंत्री आवास योजना",
        "category": "Housing", "target": ["citizen", "family"],
        "description": "Affordable housing for urban and rural poor. Subsidized home loans and grants for house construction.",
        "eligibility": "EWS/LIG/MIG categories without pucca house. Annual income up to Rs.18 lakh.",
        "amount": "Rs.1.5 lakh - Rs.2.67 lakh subsidy", "deadline": "March 2026",
        "documents": ["Aadhaar Card", "Income Certificate", "Land Documents"],
        "apply_link": "https://pmaymis.gov.in", "ministry": "Ministry of Housing",
        "tags": ["housing", "home", "awas", "shelter", "rural", "urban", "घर"]
    },
    {
        "id": 5, "name": "National Scholarship Portal", "name_hi": "राष्ट्रीय छात्रवृत्ति पोर्टल",
        "category": "Education", "target": ["student"],
        "description": "Central platform for all government scholarships for SC/ST/OBC/minority students from pre-matric to PhD level.",
        "eligibility": "Students from SC/ST/OBC/Minority communities with income below Rs.2.5 lakh.",
        "amount": "Rs.1,000 - Rs.50,000 per year depending on course", "deadline": "November 30, 2025",
        "documents": ["Aadhaar Card", "Marksheets", "Caste Certificate", "Income Certificate", "Bank Account"],
        "apply_link": "https://scholarships.gov.in", "ministry": "Ministry of Education",
        "tags": ["scholarship", "sc", "st", "obc", "minority", "student", "education", "छात्रवृत्ति"]
    },
    {
        "id": 6, "name": "PM Mudra Yojana", "name_hi": "पीएम मुद्रा योजना",
        "category": "Employment", "target": ["entrepreneur", "self-employed"],
        "description": "Micro-finance loans for non-farm income generating activities. Three tiers: Shishu, Kishore, and Tarun.",
        "eligibility": "Non-farm small business enterprises, artisans, traders.",
        "amount": "Up to Rs.10 lakh loan", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Business Plan", "Bank Statements"],
        "apply_link": "https://mudra.org.in", "ministry": "Ministry of Finance",
        "tags": ["loan", "business", "mudra", "entrepreneur", "self-employment", "startup", "व्यापार"]
    },
    {
        "id": 7, "name": "PM Jan Dhan Yojana", "name_hi": "पीएम जन धन योजना",
        "category": "Finance", "target": ["citizen"],
        "description": "Zero-balance bank accounts with RuPay debit card, accident insurance, and overdraft facility.",
        "eligibility": "Any Indian citizen who does not have a bank account.",
        "amount": "Rs.1 lakh accident insurance + Rs.10,000 overdraft", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "PAN Card (optional)"],
        "apply_link": "https://pmjdy.gov.in", "ministry": "Ministry of Finance",
        "tags": ["bank", "account", "jan dhan", "financial inclusion", "insurance"]
    },
    {
        "id": 8, "name": "Sukanya Samriddhi Yojana", "name_hi": "सुकन्या समृद्धि योजना",
        "category": "Women & Child", "target": ["girl", "parent"],
        "description": "Small savings scheme for girl child education and marriage with high interest and tax benefits.",
        "eligibility": "Girls below 10 years. Account opened by parents or guardians.",
        "amount": "8.2% interest rate per year", "deadline": "Ongoing",
        "documents": ["Girl Birth Certificate", "Parent Aadhaar", "PAN Card"],
        "apply_link": "https://nsiindia.gov.in", "ministry": "Ministry of Finance",
        "tags": ["girl", "daughter", "savings", "education", "marriage", "sukanya", "बेटी"]
    },
    {
        "id": 9, "name": "Atal Pension Yojana", "name_hi": "अटल पेंशन योजना",
        "category": "Pension", "target": ["worker", "unorganized sector"],
        "description": "Guaranteed pension scheme for unorganized sector workers. Monthly pension after age 60.",
        "eligibility": "Indian citizens aged 18-40 years with bank account.",
        "amount": "Rs.1,000 - Rs.5,000 monthly pension", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Bank Account", "Mobile Number"],
        "apply_link": "https://npscra.nsdl.co.in", "ministry": "Ministry of Finance",
        "tags": ["pension", "retirement", "old age", "senior", "atal", "पेंशन"]
    },
    {
        "id": 10, "name": "Beti Bachao Beti Padhao", "name_hi": "बेटी बचाओ बेटी पढ़ाओ",
        "category": "Women & Child", "target": ["girl", "women", "parent"],
        "description": "Scheme to address declining child sex ratio and promote girl child education and welfare.",
        "eligibility": "Girl child and families. Focus districts across India.",
        "amount": "Educational incentives and support", "deadline": "Ongoing",
        "documents": ["Birth Certificate", "School Enrollment Proof"],
        "apply_link": "https://wcd.nic.in", "ministry": "Ministry of Women & Child Development",
        "tags": ["girl", "education", "women", "beti", "child", "empowerment"]
    },
    {
        "id": 11, "name": "PM SVANidhi Scheme", "name_hi": "पीएम स्वनिधि योजना",
        "category": "Employment", "target": ["street vendor"],
        "description": "Micro-credit loan for street vendors. Rs.10,000 initial loan, upgradable to Rs.50,000.",
        "eligibility": "Street vendors with vending certificate or letter of recommendation.",
        "amount": "Rs.10,000 - Rs.50,000 loan", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Vendor Certificate", "Bank Account"],
        "apply_link": "https://pmsvanidhi.mohua.gov.in", "ministry": "Ministry of Housing & Urban Affairs",
        "tags": ["vendor", "street", "loan", "small business", "rehdi", "thela"]
    },
    {
        "id": 12, "name": "PMEGP - Employment Generation", "name_hi": "पीएमईजीपी",
        "category": "Employment", "target": ["unemployed", "youth"],
        "description": "Subsidy for setting up micro-enterprises in non-farm sector. 15-35% subsidy on project cost.",
        "eligibility": "Any Indian citizen above 18 years. Min 8th pass for projects above Rs.10 lakh.",
        "amount": "15-35% subsidy + bank loan", "deadline": "Ongoing",
        "documents": ["Aadhaar Card", "Education Certificate", "Project Report"],
        "apply_link": "https://kviconline.gov.in", "ministry": "Ministry of MSME",
        "tags": ["employment", "startup", "youth", "subsidy", "business", "loan", "रोजगार"]
    }
]

def search_schemes_locally(query):
    query_lower = query.lower()
    results = []
    for scheme in SCHEMES_DB:
        score = 0
        search_text = (scheme["name"] + " " + scheme["description"] + " " +
                      scheme["eligibility"] + " " + " ".join(scheme["tags"])).lower()
        for word in query_lower.split():
            if len(word) > 2 and word in search_text:
                score += 1
        if score > 0:
            results.append((score, scheme))
    results.sort(key=lambda x: x[0], reverse=True)
    return [s for _, s in results[:6]]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search_schemes():
    data = request.json
    query = data.get('query', '')
    user_profile = data.get('profile', {})
    language = data.get('language', 'en')

    if not query:
        return jsonify({"error": "Query is required"}), 400

    local_results = search_schemes_locally(query)

    try:
        profile_context = ""
        if user_profile and any(user_profile.values()):
            profile_context = f"""
User Profile: Age={user_profile.get('age','?')}, Category={user_profile.get('category','General')}, 
Education={user_profile.get('education','?')}, Occupation={user_profile.get('occupation','?')}, 
Income={user_profile.get('income','?')}, State={user_profile.get('location','India')}"""

        schemes_text = ""
        for s in local_results[:4]:
            schemes_text += f"\n- {s['name']}: {s['description'][:120]} | Benefit: {s['amount']}"

        lang_instruction = "Respond in Hindi using Devanagari script" if language == 'hi' else "Respond in clear English"
        prompt = f"""You are a helpful Indian government scheme advisor. {lang_instruction}.

User query: "{query}"
{profile_context}

Relevant schemes:
{schemes_text if schemes_text else "No direct matches found."}

Give a warm, helpful response (under 100 words) that:
1. Answers their query simply
2. Names the best matching scheme and its key benefit
3. Tells next step to apply
Use simple everyday language."""

        response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        ai_response = response.text
    except Exception as e:
        ai_response = f"Found {len(local_results)} relevant schemes for you. Please check the results below."

    return jsonify({
        "success": True,
        "query": query,
        "ai_response": ai_response,
        "schemes": local_results[:4],
        "total_found": len(local_results)
    })

@app.route('/api/explain', methods=['POST'])
def explain_scheme():
    data = request.json
    scheme_id = data.get('scheme_id')
    language = data.get('language', 'en')

    scheme = next((s for s in SCHEMES_DB if s['id'] == scheme_id), None)
    if not scheme:
        return jsonify({"error": "Scheme not found"}), 404

    try:
        lang = "Hindi (Devanagari script)" if language == 'hi' else "English"
        prompt = f"""Explain this government scheme simply in {lang} for a common citizen:

Scheme: {scheme['name']}
Description: {scheme['description']}
Eligibility: {scheme['eligibility']}
Benefit: {scheme['amount']}
Documents: {', '.join(scheme['documents'])}

Write 3 short paragraphs:
1. What this scheme gives you
2. Who can apply (simple words)
3. How to apply and documents needed
Keep it very simple and encouraging."""

        response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        return jsonify({"explanation": response.text, "scheme": scheme})
    except Exception as e:
        return jsonify({"error": str(e), "scheme": scheme}), 500

@app.route('/api/schemes/all', methods=['GET'])
def get_all_schemes():
    category = request.args.get('category', '')
    filtered = [s for s in SCHEMES_DB if s['category'].lower() == category.lower()] if category else SCHEMES_DB
    return jsonify({"schemes": filtered, "total": len(filtered)})

@app.route('/api/categories', methods=['GET'])
def get_categories():
    cats = {}
    for s in SCHEMES_DB:
        c = s['category']
        cats[c] = cats.get(c, 0) + 1
    return jsonify({"categories": [{"name": k, "count": v} for k, v in cats.items()]})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
