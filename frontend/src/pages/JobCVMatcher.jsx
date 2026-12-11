import { useState } from 'react';
import Sidebar from '../components/Sidebar';
import API from '../services/api';

function JobCVMatcher() {
  const [cvSkills, setCvSkills] = useState('');
  const [jobDescription, setJobDescription] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const matchCV = async () => {
    if (!cvSkills.trim() || !jobDescription.trim()) {
      alert('Please enter both your CV skills and Job Description.');
      return;
    }

    if (cvSkills.trim().length < 20 || jobDescription.trim().length < 20) {
      alert('Both fields must contain at least 20 characters.');
      return;
    }

    setLoading(true);
    setResult(null);

    try {
      const response = await API.post('/api/job-matching/predict', {
        resume: cvSkills.trim(),
        job_description: jobDescription.trim(),
      });

      const data = response.data;

      setResult({
        percentage: data.final_score,
        semanticScore: data.semantic_score,
        skillCoverage: data.skill_coverage,
        recommendation: data.recommendation,
        matchedSkills: data.matched_skills,
        missingSkills: data.missing_skills,
        resumeSkillsCount: data.resume_skills_count,
        requiredSkillsCount: data.required_skills_count,
      });

    } catch (error) {
      const message = error.response?.data?.detail;
      alert(message || 'CV matching failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const resetForm = () => {
    setCvSkills('');
    setJobDescription('');
    setResult(null);
  };

  return (
    <div className="min-h-screen bg-gray-50 flex">
      <Sidebar />

      <main className="flex-1 min-w-0 p-5 md:p-8">

        {/* Header */}
        <div className="mb-8">
          <p className="text-sm font-semibold text-blue-600 mb-2">
            CAREER DEVELOPMENT
          </p>

          <h1 className="text-3xl font-bold text-gray-800">
            Job-CV Matcher
          </h1>

          <p className="text-gray-500 mt-2">
            Compare your CV with a job description and discover
            how well your skills match the job requirements.
          </p>
        </div>

        {/* Input Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">

          {/* CV Skills */}
          <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm">

            <h2 className="text-lg font-bold text-gray-800 mb-4">
              Your CV Skills
            </h2>

            <textarea
              rows="8"
              value={cvSkills}
              onChange={(e) => setCvSkills(e.target.value)}
              placeholder="Example: HTML, CSS, JavaScript, React, Python..."
              className="w-full border border-gray-300 rounded-xl p-4 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Enter your CV skills separated by commas (at least 20 characters).
            </p>

          </div>

          {/* Job Description */}
          <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm">

            <h2 className="text-lg font-bold text-gray-800 mb-4">
              Job Description
            </h2>

            <textarea
              rows="8"
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              placeholder="Paste the complete job description here..."
              className="w-full border border-gray-300 rounded-xl p-4 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Paste the job requirements and responsibilities (at least 20 characters).
            </p>

          </div>

        </div>

        {/* Buttons */}
        <div className="flex flex-wrap gap-3 mb-8">

          <button
            onClick={matchCV}
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 disabled:bg-blue-400 text-white font-semibold px-7 py-3 rounded-xl transition"
          >
            {loading ? 'Analyzing CV...' : 'Analyze CV Match'}
          </button>

          <button
            onClick={resetForm}
            disabled={loading}
            className="bg-gray-200 hover:bg-gray-300 text-gray-700 font-semibold px-7 py-3 rounded-xl transition"
          >
            Reset
          </button>

        </div>

        {/* Result Section */}
        {result && (
          <div className="space-y-6">

            {/* Match Percentage */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-5">
                AI-Powered CV Match Result
              </h2>

              <div className="flex items-center gap-6 flex-wrap">

                <div className="w-28 h-28 rounded-full border-8 border-blue-100 flex items-center justify-center">
                  <span className="text-2xl font-bold text-blue-600">
                    {result.percentage.toFixed(2)}%
                  </span>
                </div>

                <div>
                  <h3 className="text-lg font-bold text-gray-800">
                    {result.recommendation}
                  </h3>

                  <p className="text-gray-500 text-sm mt-2">
                    Your CV contains {result.resumeSkillsCount} detected skills.
                    The job requires {result.requiredSkillsCount} identified skills.
                  </p>
                </div>

              </div>

              {/* Score Breakdown */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-5 mt-7">

                <div className="bg-blue-50 rounded-xl p-5">
                  <p className="text-sm text-blue-700 font-medium">
                    Semantic Similarity
                  </p>
                  <h3 className="text-2xl font-bold text-blue-800 mt-2">
                    {result.semanticScore.toFixed(2)}%
                  </h3>
                </div>

                <div className="bg-green-50 rounded-xl p-5">
                  <p className="text-sm text-green-700 font-medium">
                    Skill Coverage
                  </p>
                  <h3 className="text-2xl font-bold text-green-800 mt-2">
                    {result.skillCoverage.toFixed(2)}%
                  </h3>
                </div>

              </div>

            </div>

            {/* Matched Skills */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Matched Skills
              </h2>

              {result.matchedSkills.length > 0 ? (
                <div className="flex flex-wrap gap-3">
                  {result.matchedSkills.map(skill => (
                    <span
                      key={skill}
                      className="bg-green-50 text-green-700 border border-green-200 px-4 py-2 rounded-full text-sm font-medium"
                    >
                      ✓ {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-sm">
                  No matching skills found.
                </p>
              )}

            </div>

            {/* Missing Skills */}
            <div className="bg-white rounded-2xl border border-gray-100 shadow-sm p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Missing Skills
              </h2>

              {result.missingSkills.length > 0 ? (
                <div className="flex flex-wrap gap-3">
                  {result.missingSkills.map(skill => (
                    <span
                      key={skill}
                      className="bg-orange-50 text-orange-700 border border-orange-200 px-4 py-2 rounded-full text-sm font-medium"
                    >
                      + {skill}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-green-600 font-medium">
                  No missing skills detected.
                </p>
              )}

            </div>

            {/* Suggestions */}
            <div className="bg-blue-50 border border-blue-100 rounded-2xl p-6">

              <h2 className="text-lg font-bold text-blue-800 mb-3">
                Suggestions to Improve Your CV
              </h2>

              <ul className="list-disc pl-5 text-sm text-blue-900 space-y-2">
                {result.missingSkills.length > 0 ? (
                  <>
                    <li>Focus on learning the missing skills required for this job.</li>
                    <li>Add relevant projects to demonstrate your technical abilities.</li>
                    <li>Update your CV with relevant experience and achievements.</li>
                  </>
                ) : (
                  <>
                    <li>Your CV covers all skills identified by the matching model.</li>
                    <li>Highlight relevant projects and professional experience.</li>
                  </>
                )}
              </ul>

            </div>

            <p className="text-xs text-gray-400">
              Note: Matching score is generated using semantic similarity
              and skill coverage. It is not a hiring probability.
            </p>

          </div>
        )}

      </main>
    </div>
  );
}

export default JobCVMatcher;