import joblib


print("\n===== LOADING BEST MODEL =====")

tfidf = joblib.load(
    "models/tfidf_vectorizer.pkl"
)

model = joblib.load(
    "models/best_model.pkl"
)

print("TF-IDF vectorizer loaded.")
print("Best model loaded.")


print("\n===== JOB POSTING INPUT =====")

title = input("Enter job title: ")

company_profile = input("Enter company profile: ")

description = input("Enter job description: ")

requirements = input("Enter job requirements: ")

benefits = input("Enter job benefits: ")


job_text = (
    title + " " +
    company_profile + " " +
    description + " " +
    requirements + " " +
    benefits
)

job_text = " ".join(job_text.split())


if not job_text.strip():
    print("Error: Job posting cannot be empty.")
    exit()


print("\n===== PREDICTING =====")

job_tfidf = tfidf.transform([job_text])

prediction = model.predict(job_tfidf)[0]

decision_score = model.decision_function(job_tfidf)[0]


print("\n===== PREDICTION RESULT =====")

if prediction == 1:

    print("Prediction: FRAUDULENT")

    print("Warning: This job posting may be fake.")

else:

    print("Prediction: LEGITIMATE")

    print("This job posting appears legitimate.")


print(f"Decision score: {decision_score:.4f}")

print("\n===== PREDICTION COMPLETE =====")