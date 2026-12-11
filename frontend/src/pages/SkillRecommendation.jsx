
import { useState } from 'react';
import Sidebar from '../components/Sidebar';
import API from '../services/api';

function SkillRecommendation() {
  const [currentSkills, setCurrentSkills] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const recommendSkills = async () => {
    if (!currentSkills.trim()) {
      alert('Please enter your current skills.');
      return;
    }

    setLoading(true);
    setResult(null);

    try {
      const response = await API.post('/api/career/recommend', {
        skills: currentSkills.trim(),
      });

      setResult(response.data);

    } catch (error) {
      const message = error.response?.data?.detail;
      alert(message || 'Career recommendation failed. Please try again.');
    } finally {
      setLoading(false);
    }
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
            Career Recommendation
          </h1>

          <p className="text-gray-500 mt-2">
            Discover suitable career paths based on your existing skills.
          </p>
        </div>

        {/* Input Section */}
        <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8">

          <h2 className="text-xl font-bold text-gray-800 mb-5">
            Analyze Your Skills
          </h2>

          <div className="mb-6">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Your Current Skills
            </label>

            <textarea
              rows="5"
              value={currentSkills}
              onChange={(e) => setCurrentSkills(e.target.value)}
              placeholder="Example: Python, Java, JavaScript, React, SQL, Pandas, Machine Learning"
              className="w-full border border-gray-300 rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />

            <p className="text-xs text-gray-400 mt-2">
              Separate your skills using commas.
            </p>
          </div>

          <button
            onClick={recommendSkills}
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 disabled:bg-blue-400 text-white font-semibold px-7 py-3 rounded-xl transition"
          >
            {loading ? 'Analyzing Skills...' : 'Recommend Careers'}
          </button>
        </div>

        {/* Result Section */}
        {result && (
          <div className="space-y-6">

            {/* Detected Skills */}
            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6">

              <h2 className="text-xl font-bold text-gray-800 mb-4">
                Detected Skills
              </h2>

              <p className="text-sm text-gray-500 mb-4">
                Total skills detected: {result.total_skills}
              </p>

              <div className="flex flex-wrap gap-3">
                {result.detected_skills.map((skill, index) => (
                  <span
                    key={index}
                    className="bg-blue-50 text-blue-700 border border-blue-200 px-4 py-2 rounded-full text-sm font-medium"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>

            {/* Career Recommendations */}
            <div>
              <h2 className="text-2xl font-bold text-gray-800 mb-5">
                Your Recommended Career Paths
              </h2>

              <div className="space-y-6">

                {result.recommendations.map((career, index) => (
                  <div
                    key={index}
                    className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6"
                  >

                    {/* Career Title and Score */}
                    <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-3 mb-4">

                      <div>
                        <p className="text-sm text-blue-600 font-semibold mb-1">
                          CAREER MATCH #{index + 1}
                        </p>

                        <h3 className="text-xl font-bold text-gray-800">
                          {career.career_path}
                        </h3>
                      </div>

                      <div className="bg-blue-50 text-blue-700 px-4 py-2 rounded-xl font-bold text-lg">
                        {Number(career.score).toFixed(2)}%
                      </div>

                    </div>

                    {/* Progress Bar */}
                    <div className="w-full bg-gray-200 rounded-full h-3 mb-5">
                      <div
                        className="bg-blue-600 h-3 rounded-full transition-all"
                        style={{
                          width: `${Math.min(100, Math.max(0, career.score))}%`
                        }}
                      />
                    </div>

                    {/* Description */}
                    <p className="text-gray-600 text-sm leading-relaxed mb-6">
                      {career.description}
                    </p>

                    {/* Matched Skills */}
                    <div className="mb-5">

                      <h4 className="font-bold text-gray-800 mb-3">
                        Your Matched Skills
                      </h4>

                      {career.matched_skills.length > 0 ? (
                        <div className="flex flex-wrap gap-2">
                          {career.matched_skills.map((skill, i) => (
                            <span
                              key={i}
                              className="bg-green-50 text-green-700 border border-green-200 px-3 py-2 rounded-full text-sm"
                            >
                              ✓ {skill}
                            </span>
                          ))}
                        </div>
                      ) : (
                        <p className="text-sm text-gray-500">
                          No matching skills found.
                        </p>
                      )}

                    </div>

                    {/* Missing Skills */}
                    <div className="mb-5">

                      <h4 className="font-bold text-gray-800 mb-3">
                        Skills You Need to Learn
                      </h4>

                      {career.missing_skills.length > 0 ? (
                        <div className="flex flex-wrap gap-2">
                          {career.missing_skills.map((skill, i) => (
                            <span
                              key={i}
                              className="bg-orange-50 text-orange-700 border border-orange-200 px-3 py-2 rounded-full text-sm"
                            >
                              + {skill}
                            </span>
                          ))}
                        </div>
                      ) : (
                        <p className="text-green-600 text-sm font-medium">
                          You already have all the listed skills!
                        </p>
                      )}

                    </div>

                    {/* Recommended Tools */}
                    <div>

                      <h4 className="font-bold text-gray-800 mb-3">
                        Recommended Tools to Learn
                      </h4>

                      <div className="flex flex-wrap gap-2">
                        {career.recommended_tools.map((tool, i) => (
                          <span
                            key={i}
                            className="bg-purple-50 text-purple-700 border border-purple-200 px-3 py-2 rounded-full text-sm"
                          >
                            {tool}
                          </span>
                        ))}
                      </div>

                    </div>

                  </div>
                ))}

              </div>
            </div>

          </div>
        )}

      </main>
    </div>
  );
}

export default SkillRecommendation;
